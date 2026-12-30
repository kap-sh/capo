"""Tests for finding the account's endpoint with ``DescribeEndpoints``."""

from __future__ import annotations

import asyncio
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Callable

import pytest
from zapros import AsyncBaseHandler, BaseHandler, Request, Response

from capo_timestream_query import (
    AsyncTimestreamQueryClient,
    Credentials,
    CredentialsProvider,
    StaticAwsCredentialsProvider,
    TimestreamQueryClient,
)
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


def reply(status: int, body: dict[str, Any]) -> Response:
    return Response(status, content=json.dumps(body).encode())


def error(status: int, code: str) -> Response:
    return reply(status, {"__type": code, "Message": code})


class FakeTimestream(BaseHandler, AsyncBaseHandler):
    """Regional hosts only know ``DescribeEndpoints``; the other operations need the
    cell that serves the account."""

    def __init__(self) -> None:
        self.cell = CELL_1
        """The cell that serves the account."""
        self.advertised: list[str] | None = None
        """What ``DescribeEndpoints`` returns, when it isn't ``cell``."""
        self.discovery_replies: list[Response] = []
        """What the next ``DescribeEndpoints`` calls get instead."""
        self.invalid_endpoint: Callable[[], Response] = lambda: error(
            421, "InvalidEndpointException"
        )
        """What a cell answers when it doesn't serve the account."""
        self.meanwhile: dict[str, Callable[[], Any]] = {}
        """What happens, once, between the service's answer to an operation and its arrival."""
        self.calls: list[tuple[str, str]] = []
        self.requests: list[Request] = []

    def handle(self, request: Request) -> Response:
        operation = request.headers["X-Amz-Target"].partition(".")[2]
        self.calls.append((request.url.hostname, operation))
        self.requests.append(request)
        response = self._response(request.url.hostname, operation)
        self.meanwhile.pop(operation, lambda: None)()
        return response

    async def ahandle(self, request: Request) -> Response:
        return self.handle(request)

    def _response(self, host: str, operation: str) -> Response:
        if operation == "DescribeEndpoints":
            if self.discovery_replies:
                return self.discovery_replies.pop(0)
            addresses = [self.cell] if self.advertised is None else self.advertised
            endpoints = [
                {"Address": address, "CachePeriodInMinutes": 60}
                for address in addresses
            ]
            return reply(200, {"Endpoints": endpoints})
        if "cell" not in host and "localhost" not in host:
            return error(400, "UnknownOperationException")
        if "cell" in host and host != self.cell:
            return self.invalid_endpoint()
        return reply(200, {"CancellationMessage": "cancelled"})


class Clock:
    def __init__(self) -> None:
        self.now = 1_000_000.0

    def __call__(self) -> float:
        return self.now


class SyncCalls:
    def __init__(self, service: FakeTimestream, clock: Clock, **config: Any) -> None:
        self.client = TimestreamQueryClient(http_handler=service, **config)
        self.client._endpoint_cache._clock = clock

    def cancel_query(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return self.client.cancel_query(query_id="q", config_overrides=overrides)

    def describe_endpoints(self) -> Any:
        return self.client.describe_endpoints()


class AsyncCalls:
    def __init__(self, service: FakeTimestream, clock: Clock, **config: Any) -> None:
        self.client = AsyncTimestreamQueryClient(http_handler=service, **config)
        self.client._endpoint_cache._clock = clock

    def cancel_query(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return asyncio.run(
            self.client.cancel_query(query_id="q", config_overrides=overrides)
        )

    def describe_endpoints(self) -> Any:
        return asyncio.run(self.client.describe_endpoints())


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


@pytest.fixture(params=[SyncCalls, AsyncCalls])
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
    service.discovery_replies = [error(400, "AccessDeniedException")]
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
    service.discovery_replies = [error(400, "AccessDeniedException")]
    with pytest.raises(UnknownServiceError, match="AccessDeniedException"):
        make_client().cancel_query()
    assert service.calls == [DISCOVERY]


def test_a_throttled_discovery_is_retried(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.discovery_replies = [error(400, "ThrottlingException")]
    make_client().cancel_query()
    assert service.calls == [DISCOVERY, DISCOVERY, (CELL_1, "CancelQuery")]


def test_no_endpoints_is_an_error(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.advertised = []
    with pytest.raises(EndpointError, match="DescribeEndpoints returned no endpoints"):
        make_client().cancel_query()


@pytest.mark.parametrize(
    "answer",
    [
        # The status in the model, and the one in the API reference.
        lambda: error(421, "InvalidEndpointException"),
        lambda: error(400, "InvalidEndpointException"),
        # Without the modeled error the status has to do.
        lambda: Response(421, content=b""),
        lambda: Response(421, content=b"<html>Misdirected Request</html>"),
    ],
    ids=["421", "400", "421-empty", "421-html"],
)
def test_an_invalid_endpoint_is_replaced_and_the_call_retried(
    make_client: MakeClient, service: FakeTimestream, answer: Callable[[], Response]
) -> None:
    service.invalid_endpoint = answer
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


class RotatingCredentials(CredentialsProvider):
    """Returns another access key every time it is asked."""

    def __init__(self) -> None:
        self.resolved = 0

    def resolve_identity(self) -> Credentials:
        self.resolved += 1
        return {"access_key": f"AK{self.resolved}", "secret_key": "s"}


def signed_by(service: FakeTimestream) -> list[str]:
    """The access keys the requests are signed with."""
    credentials = re.compile(r"Credential=(\w+)/")
    keys: list[str] = []
    for request in service.requests:
        match = credentials.search(request.headers["Authorization"])
        assert match is not None
        keys.append(match[1])
    return keys


def test_an_attempt_uses_the_same_credentials_throughout(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    make_client(
        credentials=None, credentials_provider=RotatingCredentials()
    ).cancel_query()
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]
    assert signed_by(service) == ["AK1", "AK1"]


def test_a_retry_resolves_the_credentials_again(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    service.discovery_replies = [error(400, "ThrottlingException")]
    make_client(
        credentials=None, credentials_provider=RotatingCredentials()
    ).cancel_query()
    assert service.calls == [DISCOVERY, DISCOVERY, (CELL_1, "CancelQuery")]
    assert signed_by(service) == ["AK1", "AK2", "AK2"]


NOT_HOSTNAMES = [f"http://{CELL_1}", f"{CELL_1}/path", f"user@{CELL_1}", ""]


@pytest.mark.parametrize("address", NOT_HOSTNAMES)
def test_an_address_that_is_not_a_hostname_is_an_error(
    make_client: MakeClient, service: FakeTimestream, address: str
) -> None:
    service.advertised = [address]
    with pytest.raises(EndpointError, match="invalid address"):
        make_client().cancel_query()
    assert service.calls == [DISCOVERY]


@pytest.mark.parametrize("address", NOT_HOSTNAMES)
def test_an_address_that_is_not_a_hostname_does_not_replace_an_endpoint(
    make_client: MakeClient, service: FakeTimestream, clock: Clock, address: str
) -> None:
    client = make_client()
    client.cancel_query()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.advertised = [address]
    client.cancel_query()
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]
    assert all(request.url.protocol == "https:" for request in service.requests)


def test_an_unreadable_refresh_keeps_the_old_endpoint(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.discovery_replies = [Response(200, content=b"<html>proxy</html>")]
    client.cancel_query()
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def in_another_thread(call: Callable[[], Any]) -> Callable[[], None]:
    def run() -> None:
        with ThreadPoolExecutor(1) as pool:
            pool.submit(call).result(timeout=5)

    return run


def test_calls_during_a_refresh_use_the_old_endpoint(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.meanwhile["DescribeEndpoints"] = in_another_thread(client.cancel_query)
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]


def test_calls_during_the_first_discovery_run_their_own(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()
    service.meanwhile["DescribeEndpoints"] = in_another_thread(client.cancel_query)
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]


def test_a_late_refresh_does_not_bring_back_a_replaced_endpoint(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        # The refresh already got cell 1 as its answer. Another call finds out about cell 2.
        service.cell = CELL_2
        in_another_thread(client.cancel_query)()

    service.meanwhile["DescribeEndpoints"] = move
    client.cancel_query()
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        DISCOVERY,
        (CELL_2, "CancelQuery"),
        (CELL_2, "CancelQuery"),
        (CELL_2, "CancelQuery"),
    ]


def test_a_failed_refresh_uses_the_endpoint_another_call_found(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        service.cell = CELL_2
        in_another_thread(client.cancel_query)()

    service.discovery_replies = [error(400, "AccessDeniedException")]
    service.meanwhile["DescribeEndpoints"] = move
    client.cancel_query(retry_max_attempts=1)
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        DISCOVERY,
        (CELL_2, "CancelQuery"),
        (CELL_2, "CancelQuery"),
    ]


def test_a_failed_refresh_does_not_use_an_endpoint_that_stopped_working(
    make_client: MakeClient, service: FakeTimestream, clock: Clock
) -> None:
    client = make_client()
    client.cancel_query()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        service.cell = CELL_2
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.cancel_query(retry_max_attempts=1))()

    service.discovery_replies = [error(400, "AccessDeniedException")]
    service.meanwhile["DescribeEndpoints"] = move
    with pytest.raises(UnknownServiceError, match="AccessDeniedException"):
        client.cancel_query()
    assert service.calls == [DISCOVERY, (CELL_1, "CancelQuery")]


def test_a_late_first_discovery_does_not_bring_back_a_dropped_endpoint(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()

    def move() -> None:
        # The first discovery already got cell 1 as its answer. Another call gets it too,
        # and finds out that it stopped working.
        service.advertised = [CELL_1]
        service.cell = CELL_2
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.cancel_query(retry_max_attempts=1))()
        service.advertised = [CELL_2]
        service.meanwhile["CancelQuery"] = in_another_thread(client.cancel_query)

    service.meanwhile["DescribeEndpoints"] = move
    client.cancel_query()
    assert service.calls == [
        DISCOVERY,
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
        # The third call, while the first one waits for its error.
        DISCOVERY,
        (CELL_2, "CancelQuery"),
        (CELL_2, "CancelQuery"),
    ]


def test_a_late_error_does_not_drop_the_new_endpoint(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()
    client.cancel_query()
    service.cell = CELL_2
    service.calls.clear()

    service.meanwhile["CancelQuery"] = in_another_thread(client.cancel_query)
    client.cancel_query()
    assert service.calls == [
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
        DISCOVERY,
        (CELL_2, "CancelQuery"),
        (CELL_2, "CancelQuery"),
    ]


def test_a_late_error_does_not_drop_an_endpoint_that_works_again(
    make_client: MakeClient, service: FakeTimestream
) -> None:
    client = make_client()
    client.cancel_query()
    service.cell = CELL_2
    service.calls.clear()

    def recover() -> None:
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.cancel_query(retry_max_attempts=1))()
        service.cell = CELL_1
        in_another_thread(client.cancel_query)()

    service.meanwhile["CancelQuery"] = recover
    client.cancel_query()
    assert service.calls == [
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
        DISCOVERY,
        (CELL_1, "CancelQuery"),
        (CELL_1, "CancelQuery"),
    ]


def test_the_least_recently_used_endpoint_is_dropped_first(
    make_client: MakeClient, service: FakeTimestream, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(EndpointCache, "CAPACITY", 2)
    client = make_client()
    for region in ("us-east-1", "us-east-2", "us-east-1", "us-west-2"):
        client.cancel_query(region=region)
    service.calls.clear()

    client.cancel_query(region="us-east-1")
    assert service.calls == [(CELL_1, "CancelQuery")]
    client.cancel_query(region="us-east-2")
    assert service.calls[1][1] == "DescribeEndpoints"
