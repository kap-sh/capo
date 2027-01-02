"""Generated from Smithy shape ``com.amazonaws.freetier#AWSFreeTierService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_freetier._auth._signers
import capo_freetier._auth._sigv4
from capo_freetier._auth._identity import Credentials
from capo_freetier._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_freetier._auth._zapros_handler import AuthMiddleware
from capo_freetier._pagination import resolve_path as _resolve_path
from capo_freetier._services._aws_config import aaws_config
from capo_freetier._services._pipeline import (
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
    import capo_freetier.types.account_plan_type
    import capo_freetier.types.activity_id
    import capo_freetier.types.activity_summary
    import capo_freetier.types.expression
    import capo_freetier.types.filter_activity_statuses
    import capo_freetier.types.free_tier_usage
    import capo_freetier.types.get_account_activity_request
    import capo_freetier.types.get_account_activity_response
    import capo_freetier.types.get_account_plan_state_request
    import capo_freetier.types.get_account_plan_state_response
    import capo_freetier.types.get_free_tier_usage_request
    import capo_freetier.types.get_free_tier_usage_response
    import capo_freetier.types.language_code
    import capo_freetier.types.list_account_activities_request
    import capo_freetier.types.list_account_activities_response
    import capo_freetier.types.max_results
    import capo_freetier.types.next_page_token
    import capo_freetier.types.upgrade_account_plan_request
    import capo_freetier.types.upgrade_account_plan_response


class AsyncFreeTierClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncFreeTierClient:
    """A client for the ``FreeTier`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        self._config = AsyncFreeTierClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncFreeTierClientConfig = config_overrides or {}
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
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def get_account_activity(
        self,
        *,
        activity_id: "capo_freetier.types.activity_id.ActivityId",
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        language_code: Optional[
            "capo_freetier.types.language_code.LanguageCode"
        ] = None,
    ) -> "capo_freetier.types.get_account_activity_response.GetAccountActivityResponse":
        """<p> Returns a specific activity record that is available to the customer. </p>

        Args:
            activity_id (str): <p> A unique identifier that identifies the activity. </p>
            language_code (capo_freetier.types.language_code.LanguageCode, optional): <p> The language code used to return translated title and description fields. </p>

        Raises:
            capo_freetier.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of your request.</p>
            capo_freetier.errors.resource_not_found_exception.ResourceNotFoundException: <p> This exception is thrown when the requested resource cannot be found. </p>
            capo_freetier.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_freetier.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_freetier.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Fetching an Account activity by id

            >>> await client.get_account_activity(activity_id='d622f48bf4014286a2686ab10cacfb2e', language_code='en-US')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_freetier.types.get_account_activity_request.GetAccountActivityRequest]",
        ) -> AsyncOperationResponse[
            "capo_freetier.types.get_account_activity_response.GetAccountActivityResponse"
        ]:
            import capo_freetier._operations.aws_free_tier_service.get_account_activity

            (
                output,
                http_response,
            ) = await capo_freetier._operations.aws_free_tier_service.get_account_activity.async_get_account_activity(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountActivity")
        )
        input_: capo_freetier.types.get_account_activity_request.GetAccountActivityRequest = {
            "activity_id": activity_id
        }
        if language_code is not None:
            input_["language_code"] = language_code

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_plan_state(
        self, *, config_overrides: Optional[AsyncFreeTierClientConfig] = None
    ) -> "capo_freetier.types.get_account_plan_state_response.GetAccountPlanStateResponse":
        """<p> This returns all of the information related to the state of the account plan related to Free Tier. </p>

        Raises:
            capo_freetier.errors.access_denied_exception.AccessDeniedException: <p> You don't have sufficient access to perform this action. </p>
            capo_freetier.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of your request.</p>
            capo_freetier.errors.resource_not_found_exception.ResourceNotFoundException: <p> This exception is thrown when the requested resource cannot be found. </p>
            capo_freetier.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_freetier.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_freetier.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Fetching account plan state by id

            >>> await client.get_account_plan_state()
            Attempt to fetch account plan state by id with insufficient permissions

            >>> await client.get_account_plan_state()
            Internal service error

            >>> await client.get_account_plan_state()
            Attempt to fetch plan state by id for an account without account plan

            >>> await client.get_account_plan_state()
            Request rate exceeds limits

            >>> await client.get_account_plan_state()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_freetier.types.get_account_plan_state_request.GetAccountPlanStateRequest]",
        ) -> AsyncOperationResponse[
            "capo_freetier.types.get_account_plan_state_response.GetAccountPlanStateResponse"
        ]:
            import capo_freetier._operations.aws_free_tier_service.get_account_plan_state

            (
                output,
                http_response,
            ) = await capo_freetier._operations.aws_free_tier_service.get_account_plan_state.async_get_account_plan_state(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountPlanState")
        )
        input_: capo_freetier.types.get_account_plan_state_request.GetAccountPlanStateRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_free_tier_usage(
        self,
        *,
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        filter: Optional["capo_freetier.types.expression.Expression"] = None,
        max_results: Optional["capo_freetier.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_freetier.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_freetier.types.get_free_tier_usage_response.GetFreeTierUsageResponse":
        """<p>Returns a list of all Free Tier usage objects that match your filters.</p>

        Args:
            filter (capo_freetier.types.expression.Expression, optional): <p>An expression that specifies the conditions that you want each <code>FreeTierUsage</code> object to meet.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. <code>MaxResults</code> means that there can be up to the specified number of values, but there might be fewer results based on your filters.</p>
            next_token (str, optional): <p>The pagination token that indicates the next set of results to retrieve.</p>

        Raises:
            capo_freetier.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of your request.</p>
            capo_freetier.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_freetier.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_freetier.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_freetier.types.get_free_tier_usage_request.GetFreeTierUsageRequest]",
        ) -> AsyncOperationResponse[
            "capo_freetier.types.get_free_tier_usage_response.GetFreeTierUsageResponse"
        ]:
            import capo_freetier._operations.aws_free_tier_service.get_free_tier_usage

            (
                output,
                http_response,
            ) = await capo_freetier._operations.aws_free_tier_service.get_free_tier_usage.async_get_free_tier_usage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFreeTierUsage")
        )
        input_: capo_freetier.types.get_free_tier_usage_request.GetFreeTierUsageRequest = {}
        if filter is not None:
            input_["filter"] = filter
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

    async def iter_get_free_tier_usage(
        self,
        *,
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        filter: Optional["capo_freetier.types.expression.Expression"] = None,
        max_results: Optional["capo_freetier.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_freetier.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_freetier.types.free_tier_usage.FreeTierUsage]":
        _token = next_token
        while True:
            _response = await self.get_free_tier_usage(
                config_overrides=config_overrides,
                filter=filter,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("free_tier_usages",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_account_activities(
        self,
        *,
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        filter_activity_statuses: Optional[
            "capo_freetier.types.filter_activity_statuses.FilterActivityStatuses"
        ] = None,
        next_token: Optional[
            "capo_freetier.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_freetier.types.max_results.MaxResults"] = None,
        language_code: Optional[
            "capo_freetier.types.language_code.LanguageCode"
        ] = None,
    ) -> "capo_freetier.types.list_account_activities_response.ListAccountActivitiesResponse":
        """<p> Returns a list of activities that are available. This operation supports pagination and filtering by status. </p>

        Args:
            filter_activity_statuses (list[capo_freetier.types.activity_status.ActivityStatus], optional): <p> The activity status filter. This field can be used to filter the response by activities status. </p>
            next_token (str, optional): <p> A token from a previous paginated response. If this is specified, the response includes records beginning from this token (inclusive), up to the number specified by <code>maxResults</code>. </p>
            max_results (int, optional): <p> The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. </p>
            language_code (capo_freetier.types.language_code.LanguageCode, optional): <p> The language code used to return translated titles. </p>

        Raises:
            capo_freetier.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of your request.</p>
            capo_freetier.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_freetier.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_freetier.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Fetching a page of completed activities

            >>> await client.list_account_activities(filter_activity_statuses=['COMPLETED'], max_results=1, language_code='en-US')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_freetier.types.list_account_activities_request.ListAccountActivitiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_freetier.types.list_account_activities_response.ListAccountActivitiesResponse"
        ]:
            import capo_freetier._operations.aws_free_tier_service.list_account_activities

            (
                output,
                http_response,
            ) = await capo_freetier._operations.aws_free_tier_service.list_account_activities.async_list_account_activities(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccountActivities")
        )
        input_: capo_freetier.types.list_account_activities_request.ListAccountActivitiesRequest = {}
        if filter_activity_statuses is not None:
            input_["filter_activity_statuses"] = filter_activity_statuses
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if language_code is not None:
            input_["language_code"] = language_code

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_account_activities(
        self,
        *,
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
        filter_activity_statuses: Optional[
            "capo_freetier.types.filter_activity_statuses.FilterActivityStatuses"
        ] = None,
        next_token: Optional[
            "capo_freetier.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_freetier.types.max_results.MaxResults"] = None,
        language_code: Optional[
            "capo_freetier.types.language_code.LanguageCode"
        ] = None,
    ) -> "AsyncIterator[capo_freetier.types.activity_summary.ActivitySummary]":
        _token = next_token
        while True:
            _response = await self.list_account_activities(
                config_overrides=config_overrides,
                filter_activity_statuses=filter_activity_statuses,
                next_token=_token,
                max_results=max_results,
                language_code=language_code,
            )
            _page = _resolve_path(_response, ("activities",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def upgrade_account_plan(
        self,
        *,
        account_plan_type: "capo_freetier.types.account_plan_type.AccountPlanType",
        config_overrides: Optional[AsyncFreeTierClientConfig] = None,
    ) -> "capo_freetier.types.upgrade_account_plan_response.UpgradeAccountPlanResponse":
        """<p> The account plan type for the Amazon Web Services account. </p>

        Args:
            account_plan_type (capo_freetier.types.account_plan_type.AccountPlanType): <p> The target account plan type. This makes it explicit about the change and latest value of the <code>accountPlanType</code>. </p>

        Raises:
            capo_freetier.errors.access_denied_exception.AccessDeniedException: <p> You don't have sufficient access to perform this action. </p>
            capo_freetier.errors.internal_server_exception.InternalServerException: <p>An unexpected error occurred during the processing of your request.</p>
            capo_freetier.errors.resource_not_found_exception.ResourceNotFoundException: <p> This exception is thrown when the requested resource cannot be found. </p>
            capo_freetier.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_freetier.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_freetier.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Upgrading an account plan to PAID

            >>> await client.upgrade_account_plan(account_plan_type='PAID')
            Attempt to upgrade an account with insufficient permissions

            >>> await client.upgrade_account_plan(account_plan_type='PAID')
            Attempt to downgrade an account from PAID to FREE

            >>> await client.upgrade_account_plan(account_plan_type='FREE')
            Internal service error

            >>> await client.upgrade_account_plan(account_plan_type='PAID')
            Attempt to upgrade a non-existent account plan

            >>> await client.upgrade_account_plan(account_plan_type='PAID')
            Request rate exceeds limits

            >>> await client.upgrade_account_plan(account_plan_type='PAID')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_freetier.types.upgrade_account_plan_request.UpgradeAccountPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_freetier.types.upgrade_account_plan_response.UpgradeAccountPlanResponse"
        ]:
            import capo_freetier._operations.aws_free_tier_service.upgrade_account_plan

            (
                output,
                http_response,
            ) = await capo_freetier._operations.aws_free_tier_service.upgrade_account_plan.async_upgrade_account_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpgradeAccountPlan")
        )
        input_: capo_freetier.types.upgrade_account_plan_request.UpgradeAccountPlanRequest = {
            "account_plan_type": account_plan_type
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
