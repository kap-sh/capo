"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#CostOptimizationHubService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_cost_optimization_hub._auth._signers
import capo_cost_optimization_hub._auth._sigv4
from capo_cost_optimization_hub._auth._identity import Credentials
from capo_cost_optimization_hub._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_cost_optimization_hub._auth._zapros_handler import AuthMiddleware
from capo_cost_optimization_hub._pagination import resolve_path as _resolve_path
from capo_cost_optimization_hub._services._aws_config import aaws_config
from capo_cost_optimization_hub._services._pipeline import (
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
    import capo_cost_optimization_hub.types.account_enrollment_status
    import capo_cost_optimization_hub.types.account_id
    import capo_cost_optimization_hub.types.efficiency_metrics_by_group
    import capo_cost_optimization_hub.types.enrollment_status
    import capo_cost_optimization_hub.types.filter
    import capo_cost_optimization_hub.types.get_preferences_request
    import capo_cost_optimization_hub.types.get_preferences_response
    import capo_cost_optimization_hub.types.get_recommendation_request
    import capo_cost_optimization_hub.types.get_recommendation_response
    import capo_cost_optimization_hub.types.granularity_type
    import capo_cost_optimization_hub.types.list_efficiency_metrics_request
    import capo_cost_optimization_hub.types.list_efficiency_metrics_response
    import capo_cost_optimization_hub.types.list_enrollment_statuses_request
    import capo_cost_optimization_hub.types.list_enrollment_statuses_response
    import capo_cost_optimization_hub.types.list_recommendation_summaries_request
    import capo_cost_optimization_hub.types.list_recommendation_summaries_response
    import capo_cost_optimization_hub.types.list_recommendations_request
    import capo_cost_optimization_hub.types.list_recommendations_response
    import capo_cost_optimization_hub.types.max_results
    import capo_cost_optimization_hub.types.member_account_discount_visibility
    import capo_cost_optimization_hub.types.order_by
    import capo_cost_optimization_hub.types.preferred_commitment
    import capo_cost_optimization_hub.types.recommendation
    import capo_cost_optimization_hub.types.recommendation_summary
    import capo_cost_optimization_hub.types.savings_estimation_mode
    import capo_cost_optimization_hub.types.summary_metrics_list
    import capo_cost_optimization_hub.types.time_period
    import capo_cost_optimization_hub.types.update_enrollment_status_request
    import capo_cost_optimization_hub.types.update_enrollment_status_response
    import capo_cost_optimization_hub.types.update_preferences_request
    import capo_cost_optimization_hub.types.update_preferences_response


class AsyncCostOptimizationHubClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCostOptimizationHubClient:
    """A client for the ``CostOptimizationHub`` service.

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
        self._config = AsyncCostOptimizationHubClientConfig(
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
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCostOptimizationHubClientConfig = config_overrides or {}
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

    async def get_preferences(
        self, *, config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None
    ) -> "capo_cost_optimization_hub.types.get_preferences_response.GetPreferencesResponse":
        """<p>Returns a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented—estimated savings after discounts or estimated savings before discounts, for example.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.get_preferences_request.GetPreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.get_preferences_response.GetPreferencesResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.get_preferences

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.get_preferences.async_get_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPreferences")
        )
        input_: capo_cost_optimization_hub.types.get_preferences_request.GetPreferencesRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_recommendation(
        self,
        *,
        recommendation_id: str,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
    ) -> "capo_cost_optimization_hub.types.get_recommendation_response.GetRecommendationResponse":
        """<p>Returns both the current and recommended resource configuration and the estimated cost impact for a recommendation.</p> <p>The <code>recommendationId</code> is only valid for up to a maximum of 24 hours as recommendations are refreshed daily. To retrieve the <code>recommendationId</code>, use the <code>ListRecommendations</code> API.</p>

        Args:
            recommendation_id (str): <p>The ID for the recommendation.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified Amazon Resource Name (ARN) in the request doesn't exist.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.get_recommendation_request.GetRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.get_recommendation_response.GetRecommendationResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.get_recommendation

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.get_recommendation.async_get_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRecommendation")
        )
        input_: capo_cost_optimization_hub.types.get_recommendation_request.GetRecommendationRequest = {
            "recommendation_id": recommendation_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_efficiency_metrics(
        self,
        *,
        granularity: "capo_cost_optimization_hub.types.granularity_type.GranularityType",
        time_period: "capo_cost_optimization_hub.types.time_period.TimePeriod",
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        group_by: Optional[str] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        order_by: Optional["capo_cost_optimization_hub.types.order_by.OrderBy"] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cost_optimization_hub.types.list_efficiency_metrics_response.ListEfficiencyMetricsResponse":
        """<p>Returns cost efficiency metrics aggregated over time and optionally grouped by a specified dimension. The metrics provide insights into your cost optimization progress by tracking estimated savings, spending, and measures how effectively you're optimizing your Cloud resources.</p> <p>The operation supports both daily and monthly time granularities and allows grouping results by account ID, Amazon Web Services Region. Results are returned as time-series data, enabling you to analyze trends in your cost optimization performance over the specified time period.</p>

        Args:
            group_by (str, optional): <p>The dimension by which to group the cost efficiency metrics. Valid values include account ID, Amazon Web Services Region. When no grouping is specified, metrics are aggregated across all resources in the specified time period.</p>
            granularity (capo_cost_optimization_hub.types.granularity_type.GranularityType): <p>The time granularity for the cost efficiency metrics. Specify <code>Daily</code> for metrics aggregated by day, or <code>Monthly</code> for metrics aggregated by month.</p>
            time_period (capo_cost_optimization_hub.types.time_period.TimePeriod): <p>The time period for which to retrieve the cost efficiency metrics. The start date is inclusive and the end date is exclusive. Dates can be specified in either YYYY-MM-DD format or YYYY-MM format depending on the desired granularity.</p>
            max_results (int, optional): <p>The maximum number of groups to return in the response. Valid values range from 0 to 1000. Use in conjunction with <code>nextToken</code> to paginate through results when the total number of groups exceeds this limit.</p>
            order_by (capo_cost_optimization_hub.types.order_by.OrderBy, optional): <p>The ordering specification for the results. Defines which dimension to sort by and whether to sort in ascending or descending order.</p>
            next_token (str, optional): <p>The token to retrieve the next page of results. This value is returned in the response when the number of groups exceeds the specified <code>maxResults</code> value.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.list_efficiency_metrics_request.ListEfficiencyMetricsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.list_efficiency_metrics_response.ListEfficiencyMetricsResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_efficiency_metrics

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_efficiency_metrics.async_list_efficiency_metrics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEfficiencyMetrics")
        )
        input_: capo_cost_optimization_hub.types.list_efficiency_metrics_request.ListEfficiencyMetricsRequest = {
            "granularity": granularity,
            "time_period": time_period,
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if max_results is not None:
            input_["max_results"] = max_results
        if order_by is not None:
            input_["order_by"] = order_by
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_efficiency_metrics(
        self,
        *,
        granularity: "capo_cost_optimization_hub.types.granularity_type.GranularityType",
        time_period: "capo_cost_optimization_hub.types.time_period.TimePeriod",
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        group_by: Optional[str] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        order_by: Optional["capo_cost_optimization_hub.types.order_by.OrderBy"] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_cost_optimization_hub.types.efficiency_metrics_by_group.EfficiencyMetricsByGroup]":
        _token = next_token
        while True:
            _response = await self.list_efficiency_metrics(
                config_overrides=config_overrides,
                group_by=group_by,
                granularity=granularity,
                time_period=time_period,
                max_results=max_results,
                order_by=order_by,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("efficiency_metrics_by_group",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_enrollment_statuses(
        self,
        *,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        include_organization_info: Optional[bool] = None,
        account_id: Optional[
            "capo_cost_optimization_hub.types.account_id.AccountId"
        ] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_cost_optimization_hub.types.list_enrollment_statuses_response.ListEnrollmentStatusesResponse":
        """<p>Retrieves the enrollment status for an account. It can also return the list of accounts that are enrolled under the organization.</p>

        Args:
            include_organization_info (bool, optional): <p>Indicates whether to return the enrollment status for the organization.</p>
            account_id (str, optional): <p>The account ID of a member account in the organization.</p>
            next_token (str, optional): <p>The token to retrieve the next set of results.</p>
            max_results (int, optional): <p>The maximum number of objects that are returned for the request.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.list_enrollment_statuses_request.ListEnrollmentStatusesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.list_enrollment_statuses_response.ListEnrollmentStatusesResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_enrollment_statuses

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_enrollment_statuses.async_list_enrollment_statuses(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnrollmentStatuses")
        )
        input_: capo_cost_optimization_hub.types.list_enrollment_statuses_request.ListEnrollmentStatusesRequest = {}
        if include_organization_info is not None:
            input_["include_organization_info"] = include_organization_info
        if account_id is not None:
            input_["account_id"] = account_id
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_enrollment_statuses(
        self,
        *,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        include_organization_info: Optional[bool] = None,
        account_id: Optional[
            "capo_cost_optimization_hub.types.account_id.AccountId"
        ] = None,
        next_token: Optional[str] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_cost_optimization_hub.types.account_enrollment_status.AccountEnrollmentStatus]":
        _token = next_token
        while True:
            _response = await self.list_enrollment_statuses(
                config_overrides=config_overrides,
                include_organization_info=include_organization_info,
                account_id=account_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_recommendations(
        self,
        *,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        filter: Optional["capo_cost_optimization_hub.types.filter.Filter"] = None,
        order_by: Optional["capo_cost_optimization_hub.types.order_by.OrderBy"] = None,
        include_all_recommendations: Optional[bool] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cost_optimization_hub.types.list_recommendations_response.ListRecommendationsResponse":
        """<p>Returns a list of recommendations.</p>

        Args:
            filter (capo_cost_optimization_hub.types.filter.Filter, optional): <p>The constraints that you want all returned recommendations to match.</p>
            order_by (capo_cost_optimization_hub.types.order_by.OrderBy, optional): <p>The ordering of recommendations by a dimension.</p>
            include_all_recommendations (bool, optional): <p>List of all recommendations for a resource, or a single recommendation if de-duped by <code>resourceId</code>.</p>
            max_results (int, optional): <p>The maximum number of recommendations that are returned for the request.</p>
            next_token (str, optional): <p>The token to retrieve the next set of results.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.list_recommendations_request.ListRecommendationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.list_recommendations_response.ListRecommendationsResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_recommendations

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_recommendations.async_list_recommendations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendations")
        )
        input_: capo_cost_optimization_hub.types.list_recommendations_request.ListRecommendationsRequest = {}
        if filter is not None:
            input_["filter"] = filter
        if order_by is not None:
            input_["order_by"] = order_by
        if include_all_recommendations is not None:
            input_["include_all_recommendations"] = include_all_recommendations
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

    async def iter_list_recommendations(
        self,
        *,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        filter: Optional["capo_cost_optimization_hub.types.filter.Filter"] = None,
        order_by: Optional["capo_cost_optimization_hub.types.order_by.OrderBy"] = None,
        include_all_recommendations: Optional[bool] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[str] = None,
    ) -> (
        "AsyncIterator[capo_cost_optimization_hub.types.recommendation.Recommendation]"
    ):
        _token = next_token
        while True:
            _response = await self.list_recommendations(
                config_overrides=config_overrides,
                filter=filter,
                order_by=order_by,
                include_all_recommendations=include_all_recommendations,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_recommendation_summaries(
        self,
        *,
        group_by: str,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        filter: Optional["capo_cost_optimization_hub.types.filter.Filter"] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        metrics: Optional[
            "capo_cost_optimization_hub.types.summary_metrics_list.SummaryMetricsList"
        ] = None,
        next_token: Optional[str] = None,
    ) -> "capo_cost_optimization_hub.types.list_recommendation_summaries_response.ListRecommendationSummariesResponse":
        """<p>Returns a concise representation of savings estimates for resources. Also returns de-duped savings across different types of recommendations.</p> <note> <p>The following filters are not supported for this API: <code>recommendationIds</code>, <code>resourceArns</code>, and <code>resourceIds</code>.</p> </note>

        Args:
            group_by (str): <p>The grouping of recommendations by a dimension.</p>
            max_results (int, optional): <p>The maximum number of recommendations to be returned for the request.</p>
            metrics (list[capo_cost_optimization_hub.types.summary_metrics.SummaryMetrics], optional): <p>Additional metrics to be returned for the request. The only valid value is <code>savingsPercentage</code>.</p>
            next_token (str, optional): <p>The token to retrieve the next set of results.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.list_recommendation_summaries_request.ListRecommendationSummariesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.list_recommendation_summaries_response.ListRecommendationSummariesResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_recommendation_summaries

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.list_recommendation_summaries.async_list_recommendation_summaries(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendationSummaries")
        )
        input_: capo_cost_optimization_hub.types.list_recommendation_summaries_request.ListRecommendationSummariesRequest = {
            "group_by": group_by
        }
        if filter is not None:
            input_["filter"] = filter
        if max_results is not None:
            input_["max_results"] = max_results
        if metrics is not None:
            input_["metrics"] = metrics
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_recommendation_summaries(
        self,
        *,
        group_by: str,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        filter: Optional["capo_cost_optimization_hub.types.filter.Filter"] = None,
        max_results: Optional[
            "capo_cost_optimization_hub.types.max_results.MaxResults"
        ] = None,
        metrics: Optional[
            "capo_cost_optimization_hub.types.summary_metrics_list.SummaryMetricsList"
        ] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_cost_optimization_hub.types.recommendation_summary.RecommendationSummary]":
        _token = next_token
        while True:
            _response = await self.list_recommendation_summaries(
                config_overrides=config_overrides,
                filter=filter,
                group_by=group_by,
                max_results=max_results,
                metrics=metrics,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_enrollment_status(
        self,
        *,
        status: "capo_cost_optimization_hub.types.enrollment_status.EnrollmentStatus",
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        include_member_accounts: Optional[bool] = None,
    ) -> "capo_cost_optimization_hub.types.update_enrollment_status_response.UpdateEnrollmentStatusResponse":
        """<p>Updates the enrollment (opt in and opt out) status of an account to the Cost Optimization Hub service.</p> <p>If the account is a management account of an organization, this action can also be used to enroll member accounts of the organization.</p> <p>You must have the appropriate permissions to opt in to Cost Optimization Hub and to view its recommendations. When you opt in, Cost Optimization Hub automatically creates a service-linked role in your account to access its data.</p>

        Args:
            status (capo_cost_optimization_hub.types.enrollment_status.EnrollmentStatus): <p>Sets the account status.</p>
            include_member_accounts (bool, optional): <p>Indicates whether to enroll member accounts of the organization if the account is the management account or delegated administrator.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.update_enrollment_status_request.UpdateEnrollmentStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.update_enrollment_status_response.UpdateEnrollmentStatusResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.update_enrollment_status

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.update_enrollment_status.async_update_enrollment_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEnrollmentStatus")
        )
        input_: capo_cost_optimization_hub.types.update_enrollment_status_request.UpdateEnrollmentStatusRequest = {
            "status": status
        }
        if include_member_accounts is not None:
            input_["include_member_accounts"] = include_member_accounts

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_preferences(
        self,
        *,
        config_overrides: Optional[AsyncCostOptimizationHubClientConfig] = None,
        savings_estimation_mode: Optional[
            "capo_cost_optimization_hub.types.savings_estimation_mode.SavingsEstimationMode"
        ] = None,
        member_account_discount_visibility: Optional[
            "capo_cost_optimization_hub.types.member_account_discount_visibility.MemberAccountDiscountVisibility"
        ] = None,
        preferred_commitment: Optional[
            "capo_cost_optimization_hub.types.preferred_commitment.PreferredCommitment"
        ] = None,
    ) -> "capo_cost_optimization_hub.types.update_preferences_response.UpdatePreferencesResponse":
        """<p>Updates a set of preferences for an account in order to add account-specific preferences into the service. These preferences impact how the savings associated with recommendations are presented.</p>

        Args:
            savings_estimation_mode (capo_cost_optimization_hub.types.savings_estimation_mode.SavingsEstimationMode, optional): <p>Sets the "savings estimation mode" preference.</p>
            member_account_discount_visibility (capo_cost_optimization_hub.types.member_account_discount_visibility.MemberAccountDiscountVisibility, optional): <p>Sets the "member account discount visibility" preference.</p>
            preferred_commitment (capo_cost_optimization_hub.types.preferred_commitment.PreferredCommitment, optional): <p>Sets the preferences for how Reserved Instances and Savings Plans cost-saving opportunities are prioritized in terms of payment option and term length.</p>

        Raises:
            capo_cost_optimization_hub.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_cost_optimization_hub.errors.internal_server_exception.InternalServerException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_cost_optimization_hub.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_cost_optimization_hub.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_cost_optimization_hub.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_optimization_hub.types.update_preferences_request.UpdatePreferencesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_optimization_hub.types.update_preferences_response.UpdatePreferencesResponse"
        ]:
            import capo_cost_optimization_hub._operations.cost_optimization_hub_service.update_preferences

            (
                output,
                http_response,
            ) = await capo_cost_optimization_hub._operations.cost_optimization_hub_service.update_preferences.async_update_preferences(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePreferences")
        )
        input_: capo_cost_optimization_hub.types.update_preferences_request.UpdatePreferencesRequest = {}
        if savings_estimation_mode is not None:
            input_["savings_estimation_mode"] = savings_estimation_mode
        if member_account_discount_visibility is not None:
            input_["member_account_discount_visibility"] = (
                member_account_discount_visibility
            )
        if preferred_commitment is not None:
            input_["preferred_commitment"] = preferred_commitment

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
