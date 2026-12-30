from __future__ import annotations

import threading
import time
from collections import OrderedDict
from dataclasses import dataclass, replace
from typing import TYPE_CHECKING, Callable, TypeVar

from capo_timestream_query._auth._providers import StaticAwsCredentialsProvider
from capo_timestream_query._rule_engine._endpoint_runtime import (
    EndpointError,
    is_valid_host_label,
)
from capo_timestream_query._services._pipeline import (
    AsyncInterceptor,
    AsyncNextFn,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    Interceptor,
    NextFn,
    OperationOptions,
    OperationRequest,
    OperationResponse,
    logger,
)
from capo_timestream_query.errors import ServiceError
from capo_timestream_query.errors.invalid_endpoint_exception import (
    InvalidEndpointException,
)

if TYPE_CHECKING:
    import capo_timestream_query.types.describe_endpoints_response

TInput = TypeVar("TInput")
TOutput = TypeVar("TOutput")

# Access key ID, region, use_fips and use_dual_stack: what decides which endpoint
# the service returns.
CacheKey = tuple[str | None, str | None, bool | None, bool | None]


@dataclass
class _CachedEndpoint:
    # None until one is discovered.
    url: str | None = None
    refresh_at: float = 0.0


class EndpointCache:
    """The endpoints one client has discovered."""

    CAPACITY: int = 1000
    # Refresh once this much of the TTL has passed: the old endpoint still works
    # then, so other calls can go on using it.
    REFRESH_AFTER: float = 0.9
    # Seconds to wait before asking again when a refresh fails.
    REFRESH_RETRY_DELAY: float = 60.0

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._endpoints: OrderedDict[CacheKey, _CachedEndpoint] = OrderedDict()
        self._lock: threading.Lock = threading.Lock()

    def lookup(self, key: CacheKey) -> tuple[_CachedEndpoint, bool]:
        """Return the cached endpoint, and whether the caller has to discover a new one.

        Only one caller is told to refresh an endpoint. The others get the old one meanwhile.
        """
        with self._lock:
            endpoint = self._endpoints.setdefault(key, _CachedEndpoint())
            self._endpoints.move_to_end(key)
            if len(self._endpoints) > self.CAPACITY:
                self._endpoints.popitem(last=False)
            now = self._clock()
            if now < endpoint.refresh_at:
                return endpoint, False
            if endpoint.url is not None:
                endpoint.refresh_at = now + self.REFRESH_RETRY_DELAY
            return endpoint, True

    def store(
        self, key: CacheKey, url: str, *, ttl: float, old: _CachedEndpoint
    ) -> str:
        """Cache a URL in place of ``old``, the entry ``lookup`` returned, and return the one
        to use. ``ttl`` is in seconds."""
        with self._lock:
            current = self._endpoints.get(key)
            if current is not old:
                # Another call dropped or replaced it meanwhile, so it knows better.
                return current.url if current and current.url else url
            self._endpoints[key] = _CachedEndpoint(
                url, refresh_at=self._clock() + ttl * self.REFRESH_AFTER
            )
            return url

    def discard(self, key: CacheKey, url: str) -> None:
        """Forget a URL that stopped working, unless another call has replaced it already."""
        with self._lock:
            endpoint = self._endpoints.get(key)
            if endpoint is not None and endpoint.url == url:
                del self._endpoints[key]


def _cache_key(
    options: OperationOptions | AsyncOperationOptions, access_key: str | None
) -> CacheKey:
    return access_key, options.region, options.use_fips, options.use_dual_stack


def _store_first(
    cache: EndpointCache,
    key: CacheKey,
    output: capo_timestream_query.types.describe_endpoints_response.DescribeEndpointsResponse,
    old: _CachedEndpoint,
) -> str:
    if not output["endpoints"]:
        raise EndpointError("DescribeEndpoints returned no endpoints")
    # They come in order of priority.
    endpoint = output["endpoints"][0]
    address = endpoint["address"]
    # Only a hostname, so that nothing in it can turn off HTTPS.
    if not is_valid_host_label(address, allow_subdomains=True):
        raise EndpointError(f"DescribeEndpoints returned an invalid address: {address}")
    url = f"https://{address}"
    logger.debug("discovered endpoint %s", url, extra={"endpoint": url})
    return cache.store(key, url, ttl=endpoint["cache_period_in_minutes"] * 60, old=old)


def _is_invalid_endpoint(exc: ServiceError) -> bool:
    # The model says 421 and the API reference 400, so accept the error with any status,
    # and 421 without the error.
    return isinstance(exc, InvalidEndpointException) or exc.response.status == 421


def _log_failed_refresh(url: str, exc: Exception) -> None:
    logger.debug(
        "endpoint discovery failed: %r, still using %s",
        exc,
        url,
        extra={"endpoint": url, "error": exc},
    )


def discover_endpoint(cache: EndpointCache) -> Interceptor[TInput, TOutput]:
    """Send the call to the endpoint ``DescribeEndpoints`` returns.

    Runs inside ``retry()``, so both a failed discovery and an endpoint that stopped working
    are retried like any other failure. A custom endpoint is used as it is.
    """

    def interceptor(
        request: OperationRequest[TInput], next: NextFn[TInput, TOutput]
    ) -> OperationResponse[TOutput]:
        from capo_timestream_query._operations.timestream_20181101.describe_endpoints import (
            describe_endpoints,
        )

        options = request.options
        if options.endpoint is not None:
            return next(request)
        access_key = None
        if options.credentials_provider is not None and not options.anonymous:
            # The provider can return other credentials the next time, so resolve them once
            # for both requests. A retry asks the original provider again.
            credentials = options.credentials_provider.resolve_identity()
            access_key = credentials["access_key"]
            options = replace(
                options, credentials_provider=StaticAwsCredentialsProvider(credentials)
            )
        key = _cache_key(options, access_key)
        endpoint, must_discover = cache.lookup(key)
        url = endpoint.url
        if must_discover:
            try:
                output, response = describe_endpoints(options, {})
                response.close()
                url = _store_first(cache, key, output, old=endpoint)
            except Exception as exc:
                # Another call may have dropped or replaced the old endpoint meanwhile.
                url = cache.lookup(key)[0].url
                if url is None:
                    raise
                _log_failed_refresh(url, exc)
        options.discovered_endpoint = url
        try:
            return next(replace(request, options=options))
        except ServiceError as exc:
            if url is not None and _is_invalid_endpoint(exc):
                cache.discard(key, url)
                # The next attempt discovers a new endpoint.
                exc.is_retryable = True
            raise

    return interceptor


def adiscover_endpoint(cache: EndpointCache) -> AsyncInterceptor[TInput, TOutput]:
    """Send the call to the endpoint ``DescribeEndpoints`` returns.

    Runs inside ``aretry()``, so both a failed discovery and an endpoint that stopped working
    are retried like any other failure. A custom endpoint is used as it is.
    """

    async def interceptor(
        request: AsyncOperationRequest[TInput], next: AsyncNextFn[TInput, TOutput]
    ) -> AsyncOperationResponse[TOutput]:
        from capo_timestream_query._operations.timestream_20181101.describe_endpoints import (
            async_describe_endpoints,
        )

        options = request.options
        if options.endpoint is not None:
            return await next(request)
        access_key = None
        if options.credentials_provider is not None and not options.anonymous:
            # The provider can return other credentials the next time, so resolve them once
            # for both requests. A retry asks the original provider again.
            credentials = await options.credentials_provider.aresolve_identity()
            access_key = credentials["access_key"]
            options = replace(
                options, credentials_provider=StaticAwsCredentialsProvider(credentials)
            )
        key = _cache_key(options, access_key)
        endpoint, must_discover = cache.lookup(key)
        url = endpoint.url
        if must_discover:
            try:
                output, response = await async_describe_endpoints(options, {})
                await response.aclose()
                url = _store_first(cache, key, output, old=endpoint)
            except Exception as exc:
                # Another call may have dropped or replaced the old endpoint meanwhile.
                url = cache.lookup(key)[0].url
                if url is None:
                    raise
                _log_failed_refresh(url, exc)
        options.discovered_endpoint = url
        try:
            return await next(replace(request, options=options))
        except ServiceError as exc:
            if url is not None and _is_invalid_endpoint(exc):
                cache.discard(key, url)
                # The next attempt discovers a new endpoint.
                exc.is_retryable = True
            raise

    return interceptor
