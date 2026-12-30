"""Tests for finding the account's endpoint with ``DescribeEndpoints``."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any, Callable

import pytest
from zapros import AsyncBaseHandler, BaseHandler, Request, Response

from capo_timestream_query import AsyncTimestreamQueryClient, TimestreamQueryClient
from capo_timestream_query._rule_engine._endpoint_runtime import EndpointError
from capo_timestream_query._services import _pipeline
from capo_timestream_query._services._aws_config import load_aws_settings
from capo_timestream_query._services._endpoint_discovery import EndpointCache
from capo_timestream_query.errors import UnknownServiceError
from capo_timestream_query.errors.invalid_endpoint_exception import (
    InvalidEndpointException,
)

REGIONAL = "query.timestream.us-east-1.amazonaws.com"
CELL_1 = "query-cell1.timestream.us-east-1.amazonaws.com"
CELL_2 = "query-cell2.timestream.us-east-1.amazonaws.com"

DISCOVERY = (REGIONAL, "DescribeEndpoints")
MINUTE = 60.0


class FakeTimestream(BaseHandler, AsyncBaseHandler):
    """Regional hosts only know ``DescribeEndpoints``; the other operations need the
    cell that serves the account."""

    def __init__(self) -> None:
        self.cell = CELL_1
        """The cell that serves the account."""
        self.advertised: list[str] | None = None
        """What ``DescribeEndpoints`` returns, when it isn't ``cell``."""
        self.discovery_errors: list[tuple[int, str]] = []
        """What the next ``DescribeEndpoints`` calls fail with."""
        self.calls: list[tuple[str, str]] = []
        self.requests: list[Request] = []

    def handle(self, request: Request) -> Response:
        host = request.url.hostname
        operation = request.headers["X-Amz-Target"].partition(".")[2]
        self.calls.append((host, operation))
        self.requests.append(request)
        if operation == "DescribeEndpoints":
            if self.discovery_errors:
                return self._error(*self.discovery_errors.pop(0))
            addresses = [self.cell] if self.advertised is None else self.advertised
            return self._json(
                200,
                {
                    "Endpoints": [
                        {"Address": address, "CachePeriodInMinutes": 60}
                        for address in addresses
                    ]
                },
            )
        if "cell" not in host and "localhost" not in host:
            return self._error(400, "UnknownOperationException")
        if "cell" in host and host != self.cell:
            return self._error(421, "InvalidEndpointException")
        return self._json(200, {"CancellationMessage": "cancelled"})

    async def ahandle(self, request: Request) -> Response:
        return self.handle(request)

    def _error(self, status: int, code: str) -> Response:
        return self._json(status, {"__type": code, "Message": code})

    def _json(self, status: int, body: dict[str, Any]) -> Response:
        return Response(status, content=json.dumps(body).encode())


class Clock:
    def __init__(self) -> None:
        self.now = 1_000_000.0

    def __call__(self) -> float:
        return self.now


class SyncCalls:
    def __init__(self, service: FakeTimestream, clock: Clock, **config: Any) -> None:
        self._client = TimestreamQueryClient(http_handler=service, **config)
        self._client._endpoint_cache = EndpointCache(clock)

    def cancel_query(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return self._client.cancel_query(query_id="q", config_overrides=overrides)

    def describe_endpoints(self) -> Any:
        return self._client.describe_endpoints()


class AsyncCalls:
    def __init__(self, service: FakeTimestream, clock: Clock, **config: Any) -> None:
        self._client = AsyncTimestreamQueryClient(http_handler=service, **config)
        self._client._endpoint_cache = EndpointCache(clock)

    def cancel_query(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return asyncio.run(
            self._client.cancel_query(query_id="q", config_overrides=overrides)
        )

    def describe_endpoints(self) -> Any:
        return asyncio.run(self._client.describe_endpoints())


MakeClient = Callable[..., "SyncCalls | AsyncCalls"]


@pytest.fixture(autouse=True)
def clean_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Any:
    for var in ("AWS_PROFILE", "AWS_REGION", "AWS_ENDPOINT_URL", "AWS_MAX_ATTEMPTS"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("AWS_CONFIG_FILE", str(tmp_path / "no_such_config"))
    monkeypatch.setattr(_pipeline, "_retry_delay", lambda *_: 0.0)
    load_aws_settings.cache_clear()
    yield
    load_aws_settings.cache_clear()


@pytest.fixture
def service() -> FakeTimestream:
    return FakeTimestream()


@pytest.fixture
def clock() -> Clock:
    return Clock()


@pytest.fixture(params=[SyncCalls, AsyncCalls], ids=["sync", "async"])
def make_client(
    request: pytest.FixtureRequest, service: FakeTimestream, clock: Clock
) -> MakeClient:
    def make(**config: Any) -> SyncCalls | AsyncCalls:
        config.setdefault("region", "us-east-1")
        config.setdefault("credentials", {"access_key": "AK1", "secret_key": "s"})
        return request.param(service, clock, **config)

    return make


def test_a_call_goes_to_the_discovered_endpoint(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    assert make_client().cancel_query() == {"cancellation_message": "cancelled"}
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def test_both_requests_are_signed_for_the_host_they_go_to(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    make_client().cancel_query()
    assert [r.headers["Host"] for r in service.requests] == [REGIONAL, CELL_1]
    for request in service.requests:
        assert "SignedHeaders=" in request.headers["Authorization"]
        assert "host" in request.headers["Authorization"]


def test_the_endpoint_is_reused_for_most_of_its_cache_period(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    clock.now += 50 * MINUTE
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]


def test_the_first_of_several_endpoints_is_used(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.advertised = [CELL_1, CELL_2]
    make_client().cancel_query()
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def test_describe_endpoints_itself_needs_no_discovery(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    assert make_client().describe_endpoints() == {
        "endpoints": [{"address": CELL_1, "cache_period_in_minutes": 60}]
    }
    assert service.calls == [DISCOVERY]


def test_the_endpoint_is_refreshed_before_it_expires(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    service.cell = CELL_2
    service.calls.clear()

    clock.now += 59 * MINUTE
    client.cancel_query()
    assert service.calls == [DISCOVERY, (CELL_2, "CancelQuery")]


def test_a_failed_refresh_keeps_the_old_endpoint_for_a_while(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    service.calls.clear()

    clock.now += 61 * MINUTE
    service.discovery_errors = [(400, "AccessDeniedException")]
    client.cancel_query()
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]

    service.calls.clear()
    clock.now += 1 * MINUTE
    client.cancel_query()
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def test_an_error_from_the_first_discovery_is_raised(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.discovery_errors = [(400, "AccessDeniedException")]
    with pytest.raises(UnknownServiceError, match="AccessDeniedException"):
        make_client().cancel_query()
    assert service.calls == [DISCOVERY]


def test_a_throttled_discovery_is_retried(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.discovery_errors = [(400, "ThrottlingException")]
    make_client().cancel_query()
    assert service.calls == [DISCOVERY, DISCOVERY, (CELL_1, "CancelQuery")]


def test_no_endpoints_is_an_error(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.advertised = []
    with pytest.raises(EndpointError, match="DescribeEndpoints returned no endpoints"):
        make_client().cancel_query()


def test_an_invalid_endpoint_is_replaced_and_the_call_retried(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()
    client.cancel_query()
    service.cell = CELL_2
    service.calls.clear()

    assert client.cancel_query() == {"cancellation_message": "cancelled"}
    assert service.calls == [
        (CELL_1, "CancelQuery"),
        DISCOVERY,
        (CELL_2, "CancelQuery"),
    ]


def test_the_invalid_endpoint_error_is_raised_once_attempts_run_out(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.advertised = [CELL_2]
    with pytest.raises(InvalidEndpointException):
        make_client(retry_max_attempts=2).cancel_query()
    assert service.calls == [DISCOVERY, (CELL_2, "CancelQuery")] * 2


def test_a_custom_endpoint_turns_discovery_off(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    make_client(endpoint="http://localhost:8000").cancel_query()
    assert service.calls == [("localhost", "CancelQuery")]


def test_a_custom_endpoint_from_the_environment_turns_discovery_off(
    make_client: MakeClient, service: FakeTimestream, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("AWS_ENDPOINT_URL", "http://localhost:8000")
    make_client().cancel_query()
    assert service.calls == [("localhost", "CancelQuery")]


def test_a_custom_endpoint_keeps_the_invalid_endpoint_error(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    with pytest.raises(InvalidEndpointException):
        make_client(endpoint=f"https://{CELL_2}").cancel_query()
    assert service.calls == [(CELL_2, "CancelQuery")]


def test_each_access_key_has_its_own_endpoint(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    from capo_timestream_query._auth._providers import StaticAwsCredentialsProvider

    client = make_client()
    client.cancel_query()
    service.calls.clear()

    other = StaticAwsCredentialsProvider({"access_key": "AK2", "secret_key": "s"})
    client.cancel_query(credentials_provider=other)
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def test_each_region_has_its_own_endpoint(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()
    client.cancel_query()
    service.calls.clear()

    client.cancel_query(region="eu-west-1")
    assert service.calls == [
        ("query.timestream.eu-west-1.amazonaws.com", "DescribeEndpoints"),
        (CELL_1, "CancelQuery"),
    ]


def test_fips_applies_to_the_discovery_request(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    make_client(use_fips=True).cancel_query()
    assert service.calls == [
        ("query.timestream-fips.us-east-1.amazonaws.com", "DescribeEndpoints"),
        (CELL_1, "CancelQuery"),
    ]


def _key(access_key: str) -> tuple[str, str, bool, bool]:
    return (access_key, "us-east-1", False, False)


def test_only_one_caller_is_asked_to_refresh() -> None:
    clock = Clock()
    cache = EndpointCache(clock)
    cache.store(_key("AK1"), "https://old", ttl=60 * MINUTE)

    clock.now += 59 * MINUTE
    assert cache.lookup(_key("AK1")) == ("https://old", True)
    assert cache.lookup(_key("AK1")) == ("https://old", False)


def test_an_endpoint_that_was_already_replaced_is_not_dropped() -> None:
    cache = EndpointCache(Clock())
    cache.store(_key("AK1"), "https://new", ttl=60 * MINUTE)
    cache.discard(_key("AK1"), "https://old")
    assert cache.lookup(_key("AK1")) == ("https://new", False)


def test_the_least_recently_used_endpoint_is_dropped_first(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(EndpointCache, "CAPACITY", 2)
    cache = EndpointCache(Clock())
    cache.store(_key("AK1"), "https://1", ttl=60 * MINUTE)
    cache.store(_key("AK2"), "https://2", ttl=60 * MINUTE)
    cache.lookup(_key("AK1"))
    cache.store(_key("AK3"), "https://3", ttl=60 * MINUTE)

    assert cache.lookup(_key("AK1")) == ("https://1", False)
    assert cache.lookup(_key("AK2")) == (None, True)
    assert cache.lookup(_key("AK3")) == ("https://3", False)
