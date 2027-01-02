"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#AmazonConnectContactLens``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_connect_contact_lens._auth._signers
import capo_connect_contact_lens._auth._sigv4
from capo_connect_contact_lens._auth._identity import Credentials
from capo_connect_contact_lens._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_connect_contact_lens._auth._zapros_handler import AuthMiddleware
from capo_connect_contact_lens._pagination import resolve_path as _resolve_path
from capo_connect_contact_lens._services._aws_config import aaws_config
from capo_connect_contact_lens._services._pipeline import (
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
    import capo_connect_contact_lens.types.contact_id
    import capo_connect_contact_lens.types.instance_id
    import capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_request
    import capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_response
    import capo_connect_contact_lens.types.max_results
    import capo_connect_contact_lens.types.next_token
    import capo_connect_contact_lens.types.real_time_contact_analysis_segments_filter


class AsyncConnectContactLensClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncConnectContactLensClient:
    """A client for the ``ConnectContactLens`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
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
        self._config = AsyncConnectContactLensClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncConnectContactLensClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncConnectContactLensClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def list_realtime_contact_analysis_segments(
        self,
        *,
        config_overrides: Optional[AsyncConnectContactLensClientConfig] = None,
        instance_id: Optional[
            "capo_connect_contact_lens.types.instance_id.InstanceId"
        ] = None,
        contact_id: Optional[
            "capo_connect_contact_lens.types.contact_id.ContactId"
        ] = None,
        max_results: Optional[
            "capo_connect_contact_lens.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_connect_contact_lens.types.next_token.NextToken"
        ] = None,
        list_filter: Optional[
            "capo_connect_contact_lens.types.real_time_contact_analysis_segments_filter.RealTimeContactAnalysisSegmentsFilter"
        ] = None,
    ) -> "capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_response.ListRealtimeContactAnalysisSegmentsResponse":
        """<p>Provides a list of analysis segments for a real-time analysis session for voice.</p> <note> <p>Voice data is retained for 24 hours. You must invoke this API during that time.</p> </note>

        Args:
            instance_id (str, optional): <p>The identifier of the Amazon Connect instance.</p>
            contact_id (str, optional): <p>The identifier of the contact.</p>
            max_results (int, optional): <p>The maximum number of results to return per page.</p>
            next_token (str, optional): <p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>
            list_filter (capo_connect_contact_lens.types.real_time_contact_analysis_segments_filter.RealTimeContactAnalysisSegmentsFilter, optional): <p>A filter that limits the category segments returned by the operation. When provided, use <code>CategoriesAttributeFilter</code> to return only the category segments whose rules have tags that match the filter. This enforces tag-based access control on the categories that the caller can view.</p>

        Raises:
            capo_connect_contact_lens.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_connect_contact_lens.errors.internal_service_exception.InternalServiceException: <p>Request processing failed due to an error or failure with the service.</p>
            capo_connect_contact_lens.errors.invalid_request_exception.InvalidRequestException: <p>The request is not valid.</p>
            capo_connect_contact_lens.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_connect_contact_lens.errors.throttling_exception.ThrottlingException: <p>The throttling limit has been exceeded.</p>
            capo_connect_contact_lens.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_request.ListRealtimeContactAnalysisSegmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_response.ListRealtimeContactAnalysisSegmentsResponse"
        ]:
            import capo_connect_contact_lens._operations.amazon_connect_contact_lens.list_realtime_contact_analysis_segments

            (
                output,
                http_response,
            ) = await capo_connect_contact_lens._operations.amazon_connect_contact_lens.list_realtime_contact_analysis_segments.async_list_realtime_contact_analysis_segments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRealtimeContactAnalysisSegments")
        )
        input_: capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_request.ListRealtimeContactAnalysisSegmentsRequest = {}
        if instance_id is not None:
            input_["instance_id"] = instance_id
        if contact_id is not None:
            input_["contact_id"] = contact_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if list_filter is not None:
            input_["list_filter"] = list_filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_realtime_contact_analysis_segments(
        self,
        *,
        config_overrides: Optional[AsyncConnectContactLensClientConfig] = None,
        instance_id: Optional[
            "capo_connect_contact_lens.types.instance_id.InstanceId"
        ] = None,
        contact_id: Optional[
            "capo_connect_contact_lens.types.contact_id.ContactId"
        ] = None,
        max_results: Optional[
            "capo_connect_contact_lens.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_connect_contact_lens.types.next_token.NextToken"
        ] = None,
        list_filter: Optional[
            "capo_connect_contact_lens.types.real_time_contact_analysis_segments_filter.RealTimeContactAnalysisSegmentsFilter"
        ] = None,
    ) -> "AsyncIterator[capo_connect_contact_lens.types.list_realtime_contact_analysis_segments_response.ListRealtimeContactAnalysisSegmentsResponse]":
        _token = next_token
        while True:
            _response = await self.list_realtime_contact_analysis_segments(
                config_overrides=config_overrides,
                instance_id=instance_id,
                contact_id=contact_id,
                max_results=max_results,
                next_token=_token,
                list_filter=list_filter,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
