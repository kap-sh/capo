"""Generated from Smithy shape ``com.amazonaws.agentregistry#AgentRegistry``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_agent_registry._auth._signers
import capo_agent_registry._auth._sigv4
from capo_agent_registry._auth._identity import Credentials
from capo_agent_registry._auth._providers import (
    BearerTokenProvider,
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    StaticBearerTokenProvider,
    default_aws_credentials_chain,
)
from capo_agent_registry._auth._zapros_handler import AuthMiddleware
from capo_agent_registry._pagination import resolve_path as _resolve_path
from capo_agent_registry._services._aws_config import aaws_config
from capo_agent_registry._services._pipeline import (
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
    import capo_agent_registry.types.batch_get_discoverable_registry_record_request
    import capo_agent_registry.types.batch_get_discoverable_registry_record_response
    import capo_agent_registry.types.discoverable_registry_record_summary
    import capo_agent_registry.types.list_discoverable_registry_records_request
    import capo_agent_registry.types.list_discoverable_registry_records_response
    import capo_agent_registry.types.metadata_filter_expression
    import capo_agent_registry.types.registry_id_list
    import capo_agent_registry.types.registry_identifier
    import capo_agent_registry.types.registry_record_filter_list
    import capo_agent_registry.types.registry_record_summary
    import capo_agent_registry.types.registry_records_entry_list
    import capo_agent_registry.types.search_discoverable_registry_records_request
    import capo_agent_registry.types.search_discoverable_registry_records_response
    import capo_agent_registry.types.search_query
    import capo_agent_registry.types.search_type


class AsyncAgentRegistryClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    bearer_provider: BearerTokenProvider | None
    anonymous: bool | None


class AsyncAgentRegistryClient:
    """A client for the ``AgentRegistry`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        bearer: Bearer token for authentication.
        bearer_provider: Provider that resolves bearer tokens. Takes precedence over ``bearer``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        region: str | None = None,
        endpoint: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        bearer: str | None = None,
        bearer_provider: BearerTokenProvider | None = None,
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
        if (
            resolved_credentials_provider is None
            and credentials is None
            and bearer is None
            and bearer_provider is None
        ):
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        if bearer is not None and bearer_provider is not None:
            warnings.warn(
                "Both bearer and bearer_provider given; provider takes precedence"
            )
        if bearer_provider is None and bearer is not None:
            bearer_provider = StaticBearerTokenProvider(bearer)
        self._config = AsyncAgentRegistryClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "bearer_provider": bearer_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAgentRegistryClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            bearer_provider=overrides.get(
                "bearer_provider", self._config.get("bearer_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def batch_get_discoverable_registry_record(
        self,
        *,
        entries: "capo_agent_registry.types.registry_records_entry_list.RegistryRecordsEntryList",
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
    ) -> "capo_agent_registry.types.batch_get_discoverable_registry_record_response.BatchGetDiscoverableRegistryRecordResponse":
        """<p> Retrieves multiple discoverable registry records by ID from a single registry. Records that cannot be retrieved are reported individually in the <code>errors</code> list rather than failing the entire request. For each skill record that has a skill package, the operation also returns <code>artifact</code>. It contains a short-lived download URL and a SHA-256 checksum for the package of the record's latest approved revision. If the registry can't create a download URL for a package, the whole request fails.</p>

        Args:
            entries (list[capo_agent_registry.types.registry_records_entry.RegistryRecordsEntry]): <p> The registry-scoped groups of record IDs to retrieve. Currently, you can specify exactly one entry.</p>

        Raises:
            capo_agent_registry.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry.errors.unauthorized_exception.UnauthorizedException: <p>The request could not be authenticated.</p>
            capo_agent_registry.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry.types.batch_get_discoverable_registry_record_request.BatchGetDiscoverableRegistryRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry.types.batch_get_discoverable_registry_record_response.BatchGetDiscoverableRegistryRecordResponse"
        ]:
            import capo_agent_registry._operations.agent_registry.batch_get_discoverable_registry_record

            (
                output,
                http_response,
            ) = await capo_agent_registry._operations.agent_registry.batch_get_discoverable_registry_record.async_batch_get_discoverable_registry_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry.types.batch_get_discoverable_registry_record_response.BatchGetDiscoverableRegistryRecordResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry.types.batch_get_discoverable_registry_record_response

            return capo_agent_registry.types.batch_get_discoverable_registry_record_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchGetDiscoverableRegistryRecord", redact_output=_redact_output
            ),
        )
        input_: capo_agent_registry.types.batch_get_discoverable_registry_record_request.BatchGetDiscoverableRegistryRecordRequest = {
            "entries": entries
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_discoverable_registry_records(
        self,
        *,
        registry_id: "capo_agent_registry.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        filters: Optional[
            "capo_agent_registry.types.registry_record_filter_list.RegistryRecordFilterList"
        ] = None,
    ) -> "capo_agent_registry.types.list_discoverable_registry_records_response.ListDiscoverableRegistryRecordsResponse":
        """<p> Lists the discoverable registry records in a registry. You can optionally filter and paginate the results.</p>

        Args:
            registry_id (str): <p> The identifier of the registry whose discoverable records are listed. You can provide either the full Amazon Resource Name (ARN) or the registry ID.</p>
            max_results (int, optional): <p> The maximum number of records to return in a single page. Valid values are 1 through 100.</p>
            next_token (str, optional): <p> The pagination token returned by a previous request. Use this value to retrieve the next page of results.</p>
            filters (list[capo_agent_registry.types.registry_record_filter.RegistryRecordFilter], optional): <p> The filters to apply to the discoverable registry record list.</p>

        Raises:
            capo_agent_registry.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry.errors.unauthorized_exception.UnauthorizedException: <p>The request could not be authenticated.</p>
            capo_agent_registry.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry.types.list_discoverable_registry_records_request.ListDiscoverableRegistryRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry.types.list_discoverable_registry_records_response.ListDiscoverableRegistryRecordsResponse"
        ]:
            import capo_agent_registry._operations.agent_registry.list_discoverable_registry_records

            (
                output,
                http_response,
            ) = await capo_agent_registry._operations.agent_registry.list_discoverable_registry_records.async_list_discoverable_registry_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_agent_registry.types.list_discoverable_registry_records_response.ListDiscoverableRegistryRecordsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry.types.list_discoverable_registry_records_response

            return capo_agent_registry.types.list_discoverable_registry_records_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListDiscoverableRegistryRecords", redact_output=_redact_output
            ),
        )
        input_: capo_agent_registry.types.list_discoverable_registry_records_request.ListDiscoverableRegistryRecordsRequest = {
            "registry_id": registry_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_discoverable_registry_records(
        self,
        *,
        registry_id: "capo_agent_registry.types.registry_identifier.RegistryIdentifier",
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        filters: Optional[
            "capo_agent_registry.types.registry_record_filter_list.RegistryRecordFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_agent_registry.types.discoverable_registry_record_summary.DiscoverableRegistryRecordSummary]":
        _token = next_token
        while True:
            _response = await self.list_discoverable_registry_records(
                config_overrides=config_overrides,
                registry_id=registry_id,
                max_results=max_results,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("registry_records",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_discoverable_registry_records(
        self,
        *,
        search_query: "capo_agent_registry.types.search_query.SearchQuery",
        registry_ids: "capo_agent_registry.types.registry_id_list.RegistryIdList",
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
        max_results: Optional[int] = None,
        filters: Optional[
            "capo_agent_registry.types.metadata_filter_expression.MetadataFilterExpression"
        ] = None,
        search_type: Optional[
            "capo_agent_registry.types.search_type.SearchType"
        ] = None,
        next_token: Optional[str] = None,
    ) -> "capo_agent_registry.types.search_discoverable_registry_records_response.SearchDiscoverableRegistryRecordsResponse":
        """<p> Searches the discoverable registry records in a registry using a natural language query. Returns metadata for the matching records ordered by relevance.</p> <p> Returns at most 1000 results across all pages when <code>searchType</code> is <code>KEYWORD</code>, and at most 20 results when it is <code>HYBRID</code> or <code>SEMANTIC</code>. To retrieve more records, refine the query or filters, or use <code>ListDiscoverableRegistryRecords</code> to list every record.</p>

        Args:
            search_query (str): <p> The natural language query to search for matching registry records. If you specify an empty string, the operation returns the records that match the <code>filters</code>, most recently updated first, up to the result limit for the <code>searchType</code>.</p>
            registry_ids (list[str]): <p> The registry identifiers to search within. Currently, you must specify exactly one registry identifier. You can provide either the full Amazon Web Services Resource Name (ARN) or the registry ID.</p>
            max_results (int, optional): <p> The maximum number of results to return in one page. Valid values are 1 through 50 when <code>searchType</code> is <code>KEYWORD</code>, and 1 through 20 when it is <code>HYBRID</code> or <code>SEMANTIC</code>. The default value is 10.</p>
            filters (object, optional): <p> An optional structured JSON metadata filter that narrows the search results. Supports the field-level operators <code>$eq</code>, <code>$ne</code>, and <code>$in</code>, and the logical operators <code>$and</code> and <code>$or</code> on filterable fields.</p> <p> Specifies additional filtering on custom metadata fields using the <code>customMetadata.{key}</code> prefix. For example, to filter by a custom metadata field: <code>{"customMetadata.environment": {"$eq": "production"}}</code>. For a Boolean field, you can also use a native JSON boolean value, for example: <code>{"customMetadata.requiresApproval": {"$eq": true}}</code>.</p>
            search_type (capo_agent_registry.types.search_type.SearchType, optional): <p> Specifies how the service ranks registry records against the search query. If you omit this parameter, the service uses <code>HYBRID</code> in Amazon Web Services Regions that support semantic search and <code>KEYWORD</code> in Regions that do not. The response reports the search type that the service used. Valid values are the following:</p> <ul> <li> <p> <code>KEYWORD</code> – Ranks records by keyword match between the query terms and the record name, description, descriptors, and custom metadata text values. Available in every Amazon Web Services Region.</p> </li> <li> <p> <code>SEMANTIC</code> – Ranks records by semantic similarity to the query and returns the most similar records, up to <code>maxResults</code>, even when none of them closely matches the query.</p> </li> <li> <p> <code>HYBRID</code> – Combines keyword ranking and semantic ranking.</p> </li> </ul> <p> <code>HYBRID</code> and <code>SEMANTIC</code> are available in a limited number of Regions. If you specify either one in a Region that does not support semantic search, the request fails with a <code>ValidationException</code> that has the reason <code>UnsupportedInRegion</code>.</p>
            next_token (str, optional): <p> The pagination token from a previous response. Use it to retrieve the next page of results, and send the same <code>searchQuery</code>, <code>registryIds</code>, <code>filters</code>, and <code>searchType</code> that you used for the first page. If any of them differ, the request fails with a <code>ValidationException</code>. A pagination token expires 15 minutes after the service returns the first page.</p>

        Raises:
            capo_agent_registry.errors.access_denied_exception.AccessDeniedException: <p>The caller is not authorized to perform the requested action.</p>
            capo_agent_registry.errors.internal_server_exception.InternalServerException: <p>The request failed due to an unexpected internal error; the caller may retry.</p>
            capo_agent_registry.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_agent_registry.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling; the caller may retry after a delay.</p>
            capo_agent_registry.errors.unauthorized_exception.UnauthorizedException: <p>The request could not be authenticated.</p>
            capo_agent_registry.errors.validation_exception.ValidationException: <p>The request failed validation of one or more input fields.</p>
            capo_agent_registry.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_agent_registry.types.search_discoverable_registry_records_request.SearchDiscoverableRegistryRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_agent_registry.types.search_discoverable_registry_records_response.SearchDiscoverableRegistryRecordsResponse"
        ]:
            import capo_agent_registry._operations.agent_registry.search_discoverable_registry_records

            (
                output,
                http_response,
            ) = await capo_agent_registry._operations.agent_registry.search_discoverable_registry_records.async_search_discoverable_registry_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_agent_registry.types.search_discoverable_registry_records_request.SearchDiscoverableRegistryRecordsRequest",
        ) -> dict[str, Any]:
            import capo_agent_registry.types.search_discoverable_registry_records_request

            return capo_agent_registry.types.search_discoverable_registry_records_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_agent_registry.types.search_discoverable_registry_records_response.SearchDiscoverableRegistryRecordsResponse",
        ) -> dict[str, Any]:
            import capo_agent_registry.types.search_discoverable_registry_records_response

            return capo_agent_registry.types.search_discoverable_registry_records_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SearchDiscoverableRegistryRecords",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_agent_registry.types.search_discoverable_registry_records_request.SearchDiscoverableRegistryRecordsRequest = {
            "search_query": search_query,
            "registry_ids": registry_ids,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if filters is not None:
            input_["filters"] = filters
        if search_type is not None:
            input_["search_type"] = search_type
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_discoverable_registry_records(
        self,
        *,
        search_query: "capo_agent_registry.types.search_query.SearchQuery",
        registry_ids: "capo_agent_registry.types.registry_id_list.RegistryIdList",
        config_overrides: Optional[AsyncAgentRegistryClientConfig] = None,
        max_results: Optional[int] = None,
        filters: Optional[
            "capo_agent_registry.types.metadata_filter_expression.MetadataFilterExpression"
        ] = None,
        search_type: Optional[
            "capo_agent_registry.types.search_type.SearchType"
        ] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_agent_registry.types.registry_record_summary.RegistryRecordSummary]":
        _token = next_token
        while True:
            _response = await self.search_discoverable_registry_records(
                config_overrides=config_overrides,
                search_query=search_query,
                registry_ids=registry_ids,
                max_results=max_results,
                filters=filters,
                search_type=search_type,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("registry_records",))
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
