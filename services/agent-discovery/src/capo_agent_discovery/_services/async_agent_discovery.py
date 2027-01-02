"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#BelfryGlobalDP``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_agent_discovery._auth._signers
import capo_agent_discovery._auth._sigv4
from capo_agent_discovery._auth._identity import Credentials
from capo_agent_discovery._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_agent_discovery._auth._zapros_handler import AuthMiddleware
from capo_agent_discovery._pagination import resolve_path as _resolve_path
from capo_agent_discovery._services._aws_config import aaws_config
from capo_agent_discovery._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_agent_discovery.types.max_results
    import capo_agent_discovery.types.next_token
    import capo_agent_discovery.types.public_record
    import capo_agent_discovery.types.search_filter_expression
    import capo_agent_discovery.types.search_public_records_request
    import capo_agent_discovery.types.search_public_records_response
    import capo_agent_discovery.types.search_query


class AsyncAgentDiscoveryClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_fips: bool | None
    use_dual_stack: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAgentDiscoveryClient:
    """A client for the ``AgentDiscovery`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        use_fips: bool | None = None,
        use_dual_stack: bool | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncAgentDiscoveryClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_fips": use_fips,
                "use_dual_stack": use_dual_stack,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAgentDiscoveryClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAgentDiscoveryClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            region=overrides.get("region", self._config.get("region")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def search_public_records(
        self,
        *,
        config_overrides: Optional[AsyncAgentDiscoveryClientConfig] = None,
        search_query: Optional[
            "capo_agent_discovery.types.search_query.searchQuery"
        ] = None,
        filters: Optional[
            "capo_agent_discovery.types.search_filter_expression.SearchFilterExpression"
        ] = None,
        max_results: Optional[
            "capo_agent_discovery.types.max_results.maxResults"
        ] = None,
        next_token: Optional["capo_agent_discovery.types.next_token.nextToken"] = None,
    ) -> "capo_agent_discovery.types.search_public_records_response.SearchPublicRecordsResponse":
        """Search public agent records across the authoritative + crawler indexes. Hybrid keyword + neural ranking, merged and fused (weighted RRF), with filters, org governance policy, and descriptor-visibility enforcement applied server-side. Public, authenticated (D-1).

        Args:
            search_query (str, optional): Free-text natural-language query (ARD `text`). Drives semantic + lexical ranking.
            filters (object, optional): Structured filter narrowing the results, in the grammar of Agent Registry's SearchDiscoverableRegistryRecords `filters`: `$eq`, `$ne` and `$in` on a field, with `$and` or `$or` over single-condition objects, never nested. Fields are `identifier`, `domain`, `recordType`, `descriptorType`, `provenance` and `recordVersion`, and `identifier` also takes `$prefix`. For example `{"recordType": {"$eq": "AGENT"}}` or `{"$or": [{"recordType": {"$eq": "MCP"}}, {"domain": {"$eq": "acme.com"}}]}`. <p>Limits, the same ones Agent Registry applies: at most 10 conditions, `$in` takes 1-25 values, values are strings of 1-512 characters, and `{}` is invalid. A `document` can't carry `@length`, so the service enforces these and answers a filter past them with a ValidationException, as Agent Registry does.
            max_results (int, optional): Max records per page. Default 20, max 100.
            next_token (str, optional): Opaque composite-cursor pagination token (O-DM12).

        Raises:
            capo_agent_discovery.errors.internal_server_exception.InternalServerException: Thrown on an internal defect — a bug or malformed state, not a failed dependency. <p>⚠️ Deliberately a **permanent** failure. Repeating a request that failed to serialize will fail identically, so treating a 500 as retryable would spin a poison message through redelivery forever instead of letting it reach a dead-letter queue. Dependency failures that *are* worth retrying use `ServiceUnavailableException` and its 503 instead.
            capo_agent_discovery.errors.throttling_exception.ThrottlingException: Thrown when the caller exceeds a rate/burst limit (D-9). ARD's code for it is `RATE_LIMIT_EXCEEDED`.
            capo_agent_discovery.errors.validation_exception.ValidationException: Thrown when a request fails input validation. <p>`errorCode` carries ARD's Appendix B code, `INVALID_ARGUMENT`, which ARD's OpenAPI makes a required member of every error body on the ARD surface. The Amazon-shaped and internal surfaces leave it unset.
            capo_agent_discovery.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To search for agents by keyword
            The following example searches public records for flight booking agents and returns the first match.

            >>> await client.search_public_records(search_query='book a flight', filters={'recordType': {'$eq': 'AGENT'}}, max_results=1)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_discovery.types.search_public_records_request.SearchPublicRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_discovery.types.search_public_records_response.SearchPublicRecordsResponse"
        ]:
            import capo_agent_discovery._operations.belfry_global_dp.search_public_records

            (
                output,
                http_response,
            ) = await capo_agent_discovery._operations.belfry_global_dp.search_public_records.async_search_public_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchPublicRecords")
        )
        input_: capo_agent_discovery.types.search_public_records_request.SearchPublicRecordsRequest = {}
        if search_query is not None:
            input_["search_query"] = search_query
        if filters is not None:
            input_["filters"] = filters
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_public_records(
        self,
        *,
        config_overrides: Optional[AsyncAgentDiscoveryClientConfig] = None,
        search_query: Optional[
            "capo_agent_discovery.types.search_query.searchQuery"
        ] = None,
        filters: Optional[
            "capo_agent_discovery.types.search_filter_expression.SearchFilterExpression"
        ] = None,
        max_results: Optional[
            "capo_agent_discovery.types.max_results.maxResults"
        ] = None,
        next_token: Optional["capo_agent_discovery.types.next_token.nextToken"] = None,
    ) -> "AsyncIterator[capo_agent_discovery.types.public_record.PublicRecord]":
        _token = next_token
        while True:
            _response = await self.search_public_records(
                config_overrides=config_overrides,
                search_query=search_query,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("records",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
