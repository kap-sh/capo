"""Tests for sending operations to the endpoint ``DescribeEndpoints`` returns."""

from __future__ import annotations

import asyncio
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any, Callable

import pytest
from zapros import URL, AsyncBaseHandler, BaseHandler, Request, Response

from capo_timestream_write import (
    AsyncTimestreamWriteClient,
    Credentials,
    CredentialsProvider,
    StaticAwsCredentialsProvider,
    TimestreamWriteClient,
)
from capo_timestream_write._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_timestream_write._rule_engine._endpoint_runtime import EndpointError
from capo_timestream_write._services import _pipeline
from capo_timestream_write._services._aws_config import load_aws_settings
from capo_timestream_write._services._endpoint_discovery import EndpointCache
from capo_timestream_write.errors import UnknownServiceError
from capo_timestream_write.errors.invalid_endpoint_exception import (
    InvalidEndpointException,
)


def regional(region: str = "us-east-1", *, use_fips: bool = False) -> str:
    """The host the endpoint rules give."""
    return URL(resolve(EndpointParams(Region=region, UseFIPS=use_fips)).url).hostname


REGIONAL = regional()
CELL_1 = "cell1.us-east-1.amazonaws.com"
CELL_2 = "cell2.us-east-1.amazonaws.com"

DISCOVERY = (REGIONAL, "DescribeEndpoints")
MINUTE = 60.0


def reply(status: int, body: dict[str, Any]) -> Response:
    return Response(status, content=json.dumps(body).encode())


def error(status: int, code: str) -> Response:
    return reply(status, {"__type": code, "Message": code})


class FakeService(BaseHandler, AsyncBaseHandler):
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
        return reply(200, {"Tags": []})


class Clock:
    def __init__(self) -> None:
        self.now = 1_000_000.0

    def __call__(self) -> float:
        return self.now


class SyncCalls:
    def __init__(self, service: FakeService, clock: Clock, **config: Any) -> None:
        self.client = TimestreamWriteClient(http_handler=service, **config)
        self.client._endpoint_cache._clock = clock

    def list_tags(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return self.client.list_tags_for_resource(
            resource_arn="arn", config_overrides=overrides
        )

    def describe_endpoints(self) -> Any:
        return self.client.describe_endpoints()


class AsyncCalls:
    def __init__(self, service: FakeService, clock: Clock, **config: Any) -> None:
        self.client = AsyncTimestreamWriteClient(http_handler=service, **config)
        self.client._endpoint_cache._clock = clock

    def list_tags(self, **config_overrides: Any) -> Any:
        overrides: Any = config_overrides
        return asyncio.run(
            self.client.list_tags_for_resource(
                resource_arn="arn", config_overrides=overrides
            )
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
def service() -> FakeService:
    return FakeService()


@pytest.fixture
def clock() -> Clock:
    return Clock()


@pytest.fixture(params=[SyncCalls, AsyncCalls])
def make_client(
    request: pytest.FixtureRequest, service: FakeService, clock: Clock
) -> MakeClient:
    def make(**config: Any) -> SyncCalls | AsyncCalls:
        config.setdefault("region", "us-east-1")
        config.setdefault("credentials", {"access_key": "AK1", "secret_key": "s"})
        return request.param(service, clock, **config)

    return make


def test_a_call_goes_to_the_discovered_endpoint(
    make_client: MakeClient, service: FakeService
) -> None:
    assert make_client().list_tags() == {"tags": []}
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_both_requests_are_signed_for_the_host_they_go_to(
    make_client: MakeClient, service: FakeService
) -> None:
    make_client().list_tags()
    assert [r.headers["Host"] for r in service.requests] == [REGIONAL, CELL_1]
    for request in service.requests:
        assert "SignedHeaders=" in request.headers["Authorization"]
        assert "host" in request.headers["Authorization"]


def test_the_endpoint_is_reused_for_most_of_its_cache_period(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    clock.now += 50 * MINUTE
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]


def test_the_first_of_several_endpoints_is_used(
    make_client: MakeClient, service: FakeService
) -> None:
    service.advertised = [CELL_1, CELL_2]
    make_client().list_tags()
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_describe_endpoints_itself_needs_no_discovery(
    make_client: MakeClient, service: FakeService
) -> None:
    assert make_client().describe_endpoints() == {
        "endpoints": [{"address": CELL_1, "cache_period_in_minutes": 60}]
    }
    assert service.calls == [DISCOVERY]


def test_the_endpoint_is_refreshed_before_it_expires(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    service.cell = CELL_2
    service.calls.clear()

    clock.now += 59 * MINUTE
    client.list_tags()
    assert service.calls == [DISCOVERY, (CELL_2, "ListTagsForResource")]


def test_a_failed_refresh_keeps_the_old_endpoint_for_a_while(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    clock.now += 61 * MINUTE
    service.discovery_replies = [error(400, "AccessDeniedException")]
    client.list_tags()
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]

    service.calls.clear()
    clock.now += 1 * MINUTE
    client.list_tags()
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_an_error_from_the_first_discovery_is_raised(
    make_client: MakeClient, service: FakeService
) -> None:
    service.discovery_replies = [error(400, "AccessDeniedException")]
    with pytest.raises(UnknownServiceError, match="AccessDeniedException"):
        make_client().list_tags()
    assert service.calls == [DISCOVERY]


def test_a_throttled_discovery_is_retried(
    make_client: MakeClient, service: FakeService
) -> None:
    service.discovery_replies = [error(400, "ThrottlingException")]
    make_client().list_tags()
    assert service.calls == [DISCOVERY, DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_no_endpoints_is_an_error(
    make_client: MakeClient, service: FakeService
) -> None:
    service.advertised = []
    with pytest.raises(EndpointError, match="DescribeEndpoints returned no endpoints"):
        make_client().list_tags()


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
    make_client: MakeClient, service: FakeService, answer: Callable[[], Response]
) -> None:
    service.invalid_endpoint = answer
    client = make_client()
    client.list_tags()
    service.cell = CELL_2
    service.calls.clear()

    assert client.list_tags() == {"tags": []}
    assert service.calls == [
        (CELL_1, "ListTagsForResource"),
        DISCOVERY,
        (CELL_2, "ListTagsForResource"),
    ]


def test_the_invalid_endpoint_error_is_raised_once_attempts_run_out(
    make_client: MakeClient, service: FakeService
) -> None:
    service.advertised = [CELL_2]
    with pytest.raises(InvalidEndpointException):
        make_client(retry_max_attempts=2).list_tags()
    assert service.calls == [DISCOVERY, (CELL_2, "ListTagsForResource")] * 2


def test_a_custom_endpoint_turns_discovery_off(
    make_client: MakeClient, service: FakeService
) -> None:
    make_client(endpoint="http://localhost:8000").list_tags()
    assert service.calls == [("localhost", "ListTagsForResource")]


def test_a_custom_endpoint_from_the_environment_turns_discovery_off(
    make_client: MakeClient, service: FakeService, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("AWS_ENDPOINT_URL", "http://localhost:8000")
    make_client().list_tags()
    assert service.calls == [("localhost", "ListTagsForResource")]


def test_a_custom_endpoint_keeps_the_invalid_endpoint_error(
    make_client: MakeClient, service: FakeService
) -> None:
    with pytest.raises(InvalidEndpointException):
        make_client(endpoint=f"https://{CELL_2}").list_tags()
    assert service.calls == [(CELL_2, "ListTagsForResource")]


def test_each_access_key_has_its_own_endpoint(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    other = StaticAwsCredentialsProvider({"access_key": "AK2", "secret_key": "s"})
    client.list_tags(credentials_provider=other)
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_each_region_has_its_own_endpoint(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    client.list_tags(region="eu-west-1")
    assert service.calls == [
        (regional("eu-west-1"), "DescribeEndpoints"),
        (CELL_1, "ListTagsForResource"),
    ]


def test_fips_applies_to_the_discovery_request(
    make_client: MakeClient, service: FakeService
) -> None:
    make_client(use_fips=True).list_tags()
    assert service.calls == [
        (regional(use_fips=True), "DescribeEndpoints"),
        (CELL_1, "ListTagsForResource"),
    ]


class RotatingCredentials(CredentialsProvider):
    """Returns another access key every time it is asked."""

    def __init__(self) -> None:
        self.resolved = 0

    def resolve_identity(self) -> Credentials:
        self.resolved += 1
        return {"access_key": f"AK{self.resolved}", "secret_key": "s"}


def signed_by(service: FakeService) -> list[str]:
    """The access keys the requests are signed with."""
    credentials = re.compile(r"Credential=(\w+)/")
    keys: list[str] = []
    for request in service.requests:
        match = credentials.search(request.headers["Authorization"])
        assert match is not None
        keys.append(match[1])
    return keys


def test_an_attempt_uses_the_same_credentials_throughout(
    make_client: MakeClient, service: FakeService
) -> None:
    make_client(
        credentials=None, credentials_provider=RotatingCredentials()
    ).list_tags()
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]
    assert signed_by(service) == ["AK1", "AK1"]


def test_a_retry_resolves_the_credentials_again(
    make_client: MakeClient, service: FakeService
) -> None:
    service.discovery_replies = [error(400, "ThrottlingException")]
    make_client(
        credentials=None, credentials_provider=RotatingCredentials()
    ).list_tags()
    assert service.calls == [DISCOVERY, DISCOVERY, (CELL_1, "ListTagsForResource")]
    assert signed_by(service) == ["AK1", "AK2", "AK2"]


NOT_HOSTNAMES = [f"http://{CELL_1}", f"{CELL_1}/path", f"user@{CELL_1}", ""]


@pytest.mark.parametrize("address", NOT_HOSTNAMES)
def test_an_address_that_is_not_a_hostname_is_an_error(
    make_client: MakeClient, service: FakeService, address: str
) -> None:
    service.advertised = [address]
    with pytest.raises(EndpointError, match="invalid address"):
        make_client().list_tags()
    assert service.calls == [DISCOVERY]


@pytest.mark.parametrize("address", NOT_HOSTNAMES)
def test_an_address_that_is_not_a_hostname_does_not_replace_an_endpoint(
    make_client: MakeClient, service: FakeService, clock: Clock, address: str
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.advertised = [address]
    client.list_tags()
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]
    assert all(request.url.protocol == "https:" for request in service.requests)


def test_an_unreadable_refresh_keeps_the_old_endpoint(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.discovery_replies = [Response(200, content=b"<html>proxy</html>")]
    client.list_tags()
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def in_another_thread(call: Callable[[], Any]) -> Callable[[], None]:
    def run() -> None:
        with ThreadPoolExecutor(1) as pool:
            pool.submit(call).result(timeout=5)

    return run


def test_calls_during_a_refresh_use_the_old_endpoint(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    service.calls.clear()

    clock.now += 59 * MINUTE
    service.meanwhile["DescribeEndpoints"] = in_another_thread(client.list_tags)
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]


def test_calls_during_the_first_discovery_run_their_own(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()
    service.meanwhile["DescribeEndpoints"] = in_another_thread(client.list_tags)
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]


def test_a_late_refresh_does_not_bring_back_a_replaced_endpoint(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        # The refresh already got cell 1 as its answer. Another call finds out about cell 2.
        service.cell = CELL_2
        in_another_thread(client.list_tags)()

    service.meanwhile["DescribeEndpoints"] = move
    client.list_tags()
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        DISCOVERY,
        (CELL_2, "ListTagsForResource"),
        (CELL_2, "ListTagsForResource"),
        (CELL_2, "ListTagsForResource"),
    ]


def test_a_failed_refresh_uses_the_endpoint_another_call_found(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        service.cell = CELL_2
        in_another_thread(client.list_tags)()

    service.discovery_replies = [error(400, "AccessDeniedException")]
    service.meanwhile["DescribeEndpoints"] = move
    client.list_tags(retry_max_attempts=1)
    assert service.calls == [
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        DISCOVERY,
        (CELL_2, "ListTagsForResource"),
        (CELL_2, "ListTagsForResource"),
    ]


def test_a_failed_refresh_does_not_use_an_endpoint_that_stopped_working(
    make_client: MakeClient, service: FakeService, clock: Clock
) -> None:
    client = make_client()
    client.list_tags()
    clock.now += 59 * MINUTE
    service.calls.clear()

    def move() -> None:
        service.cell = CELL_2
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.list_tags(retry_max_attempts=1))()

    service.discovery_replies = [error(400, "AccessDeniedException")]
    service.meanwhile["DescribeEndpoints"] = move
    with pytest.raises(UnknownServiceError, match="AccessDeniedException"):
        client.list_tags()
    assert service.calls == [DISCOVERY, (CELL_1, "ListTagsForResource")]


def test_a_late_first_discovery_does_not_bring_back_a_dropped_endpoint(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()

    def move() -> None:
        # The first discovery already got cell 1 as its answer. Another call gets it too,
        # and finds out that it stopped working.
        service.advertised = [CELL_1]
        service.cell = CELL_2
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.list_tags(retry_max_attempts=1))()
        service.advertised = [CELL_2]
        service.meanwhile["ListTagsForResource"] = in_another_thread(client.list_tags)

    service.meanwhile["DescribeEndpoints"] = move
    client.list_tags()
    assert service.calls == [
        DISCOVERY,
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
        # The third call, while the first one waits for its error.
        DISCOVERY,
        (CELL_2, "ListTagsForResource"),
        (CELL_2, "ListTagsForResource"),
    ]


def test_a_late_error_does_not_drop_the_new_endpoint(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()
    client.list_tags()
    service.cell = CELL_2
    service.calls.clear()

    service.meanwhile["ListTagsForResource"] = in_another_thread(client.list_tags)
    client.list_tags()
    assert service.calls == [
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
        DISCOVERY,
        (CELL_2, "ListTagsForResource"),
        (CELL_2, "ListTagsForResource"),
    ]


def test_a_late_error_does_not_drop_an_endpoint_that_works_again(
    make_client: MakeClient, service: FakeService
) -> None:
    client = make_client()
    client.list_tags()
    service.cell = CELL_2
    service.calls.clear()

    def recover() -> None:
        with pytest.raises(InvalidEndpointException):
            in_another_thread(lambda: client.list_tags(retry_max_attempts=1))()
        service.cell = CELL_1
        in_another_thread(client.list_tags)()

    service.meanwhile["ListTagsForResource"] = recover
    client.list_tags()
    assert service.calls == [
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
        DISCOVERY,
        (CELL_1, "ListTagsForResource"),
        (CELL_1, "ListTagsForResource"),
    ]


def test_the_least_recently_used_endpoint_is_dropped_first(
    make_client: MakeClient, service: FakeService, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(EndpointCache, "CAPACITY", 2)
    client = make_client()
    for region in ("us-east-1", "us-east-2", "us-east-1", "us-west-2"):
        client.list_tags(region=region)
    service.calls.clear()

    client.list_tags(region="us-east-1")
    assert service.calls == [(CELL_1, "ListTagsForResource")]
    client.list_tags(region="us-east-2")
    assert service.calls[1][1] == "DescribeEndpoints"
