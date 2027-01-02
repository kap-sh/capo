"""Generated from Smithy shape ``com.amazonaws.costexplorer#AWSInsightsIndexService``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_cost_explorer._auth._signers
import capo_cost_explorer._auth._sigv4
from capo_cost_explorer._auth._identity import Credentials
from capo_cost_explorer._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_cost_explorer._auth._zapros_handler import AuthMiddleware
from capo_cost_explorer._pagination import resolve_path as _resolve_path
from capo_cost_explorer._services._aws_config import aaws_config
from capo_cost_explorer._services._pipeline import (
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
    import capo_cost_explorer.types.account_scope
    import capo_cost_explorer.types.analyses_page_size
    import capo_cost_explorer.types.analysis_id
    import capo_cost_explorer.types.analysis_ids
    import capo_cost_explorer.types.analysis_status
    import capo_cost_explorer.types.analysis_summary
    import capo_cost_explorer.types.anomaly
    import capo_cost_explorer.types.anomaly_date_interval
    import capo_cost_explorer.types.anomaly_feedback_type
    import capo_cost_explorer.types.anomaly_monitor
    import capo_cost_explorer.types.anomaly_subscription
    import capo_cost_explorer.types.anomaly_subscription_frequency
    import capo_cost_explorer.types.approximation_dimension
    import capo_cost_explorer.types.arn
    import capo_cost_explorer.types.billing_view_arn
    import capo_cost_explorer.types.commitment_purchase_analysis_configuration
    import capo_cost_explorer.types.context
    import capo_cost_explorer.types.cost_allocation_tag
    import capo_cost_explorer.types.cost_allocation_tag_backfill_request
    import capo_cost_explorer.types.cost_allocation_tag_key_list
    import capo_cost_explorer.types.cost_allocation_tag_status
    import capo_cost_explorer.types.cost_allocation_tag_status_list
    import capo_cost_explorer.types.cost_allocation_tag_type
    import capo_cost_explorer.types.cost_allocation_tags_max_results
    import capo_cost_explorer.types.cost_and_usage_comparison
    import capo_cost_explorer.types.cost_and_usage_comparisons_max_results
    import capo_cost_explorer.types.cost_category_max_results
    import capo_cost_explorer.types.cost_category_name
    import capo_cost_explorer.types.cost_category_reference
    import capo_cost_explorer.types.cost_category_resource_association
    import capo_cost_explorer.types.cost_category_rule_version
    import capo_cost_explorer.types.cost_category_rules_list
    import capo_cost_explorer.types.cost_category_split_charge_rules_list
    import capo_cost_explorer.types.cost_category_value
    import capo_cost_explorer.types.cost_comparison_driver
    import capo_cost_explorer.types.cost_comparison_drivers_max_results
    import capo_cost_explorer.types.create_anomaly_monitor_request
    import capo_cost_explorer.types.create_anomaly_monitor_response
    import capo_cost_explorer.types.create_anomaly_subscription_request
    import capo_cost_explorer.types.create_anomaly_subscription_response
    import capo_cost_explorer.types.create_cost_category_definition_request
    import capo_cost_explorer.types.create_cost_category_definition_response
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.delete_anomaly_monitor_request
    import capo_cost_explorer.types.delete_anomaly_monitor_response
    import capo_cost_explorer.types.delete_anomaly_subscription_request
    import capo_cost_explorer.types.delete_anomaly_subscription_response
    import capo_cost_explorer.types.delete_cost_category_definition_request
    import capo_cost_explorer.types.delete_cost_category_definition_response
    import capo_cost_explorer.types.describe_cost_category_definition_request
    import capo_cost_explorer.types.describe_cost_category_definition_response
    import capo_cost_explorer.types.dimension
    import capo_cost_explorer.types.dimension_key
    import capo_cost_explorer.types.expression
    import capo_cost_explorer.types.generation_status
    import capo_cost_explorer.types.generation_summary
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.get_anomalies_request
    import capo_cost_explorer.types.get_anomalies_response
    import capo_cost_explorer.types.get_anomaly_monitors_request
    import capo_cost_explorer.types.get_anomaly_monitors_response
    import capo_cost_explorer.types.get_anomaly_subscriptions_request
    import capo_cost_explorer.types.get_anomaly_subscriptions_response
    import capo_cost_explorer.types.get_approximate_usage_records_request
    import capo_cost_explorer.types.get_approximate_usage_records_response
    import capo_cost_explorer.types.get_commitment_purchase_analysis_request
    import capo_cost_explorer.types.get_commitment_purchase_analysis_response
    import capo_cost_explorer.types.get_cost_and_usage_comparisons_request
    import capo_cost_explorer.types.get_cost_and_usage_comparisons_response
    import capo_cost_explorer.types.get_cost_and_usage_request
    import capo_cost_explorer.types.get_cost_and_usage_response
    import capo_cost_explorer.types.get_cost_and_usage_with_resources_request
    import capo_cost_explorer.types.get_cost_and_usage_with_resources_response
    import capo_cost_explorer.types.get_cost_categories_request
    import capo_cost_explorer.types.get_cost_categories_response
    import capo_cost_explorer.types.get_cost_comparison_drivers_request
    import capo_cost_explorer.types.get_cost_comparison_drivers_response
    import capo_cost_explorer.types.get_cost_forecast_request
    import capo_cost_explorer.types.get_cost_forecast_response
    import capo_cost_explorer.types.get_dimension_values_request
    import capo_cost_explorer.types.get_dimension_values_response
    import capo_cost_explorer.types.get_reservation_coverage_request
    import capo_cost_explorer.types.get_reservation_coverage_response
    import capo_cost_explorer.types.get_reservation_purchase_recommendation_request
    import capo_cost_explorer.types.get_reservation_purchase_recommendation_response
    import capo_cost_explorer.types.get_reservation_utilization_request
    import capo_cost_explorer.types.get_reservation_utilization_response
    import capo_cost_explorer.types.get_rightsizing_recommendation_request
    import capo_cost_explorer.types.get_rightsizing_recommendation_response
    import capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_request
    import capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_response
    import capo_cost_explorer.types.get_savings_plans_coverage_request
    import capo_cost_explorer.types.get_savings_plans_coverage_response
    import capo_cost_explorer.types.get_savings_plans_purchase_recommendation_request
    import capo_cost_explorer.types.get_savings_plans_purchase_recommendation_response
    import capo_cost_explorer.types.get_savings_plans_utilization_details_request
    import capo_cost_explorer.types.get_savings_plans_utilization_details_response
    import capo_cost_explorer.types.get_savings_plans_utilization_request
    import capo_cost_explorer.types.get_savings_plans_utilization_response
    import capo_cost_explorer.types.get_tags_request
    import capo_cost_explorer.types.get_tags_response
    import capo_cost_explorer.types.get_usage_forecast_request
    import capo_cost_explorer.types.get_usage_forecast_response
    import capo_cost_explorer.types.granularity
    import capo_cost_explorer.types.group_definitions
    import capo_cost_explorer.types.list_commitment_purchase_analyses_request
    import capo_cost_explorer.types.list_commitment_purchase_analyses_response
    import capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_request
    import capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_response
    import capo_cost_explorer.types.list_cost_allocation_tags_request
    import capo_cost_explorer.types.list_cost_allocation_tags_response
    import capo_cost_explorer.types.list_cost_category_definitions_request
    import capo_cost_explorer.types.list_cost_category_definitions_response
    import capo_cost_explorer.types.list_cost_category_resource_associations_request
    import capo_cost_explorer.types.list_cost_category_resource_associations_response
    import capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_request
    import capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_response
    import capo_cost_explorer.types.list_tags_for_resource_request
    import capo_cost_explorer.types.list_tags_for_resource_response
    import capo_cost_explorer.types.lookback_period_in_days
    import capo_cost_explorer.types.max_results
    import capo_cost_explorer.types.metric
    import capo_cost_explorer.types.metric_name
    import capo_cost_explorer.types.metric_names
    import capo_cost_explorer.types.monitor_arn_list
    import capo_cost_explorer.types.next_page_token
    import capo_cost_explorer.types.nullable_non_negative_double
    import capo_cost_explorer.types.page_size
    import capo_cost_explorer.types.payment_option
    import capo_cost_explorer.types.prediction_interval_level
    import capo_cost_explorer.types.provide_anomaly_feedback_request
    import capo_cost_explorer.types.provide_anomaly_feedback_response
    import capo_cost_explorer.types.recommendation_detail_id
    import capo_cost_explorer.types.recommendation_id_list
    import capo_cost_explorer.types.recommendations_page_size
    import capo_cost_explorer.types.reservation_purchase_recommendation
    import capo_cost_explorer.types.resource_tag_key_list
    import capo_cost_explorer.types.resource_tag_list
    import capo_cost_explorer.types.resource_types_filter_input
    import capo_cost_explorer.types.rightsizing_recommendation
    import capo_cost_explorer.types.rightsizing_recommendation_configuration
    import capo_cost_explorer.types.savings_plans_data_types
    import capo_cost_explorer.types.search_string
    import capo_cost_explorer.types.service_specification
    import capo_cost_explorer.types.sort_definition
    import capo_cost_explorer.types.sort_definitions
    import capo_cost_explorer.types.start_commitment_purchase_analysis_request
    import capo_cost_explorer.types.start_commitment_purchase_analysis_response
    import capo_cost_explorer.types.start_cost_allocation_tag_backfill_request
    import capo_cost_explorer.types.start_cost_allocation_tag_backfill_response
    import capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_request
    import capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_response
    import capo_cost_explorer.types.subscribers
    import capo_cost_explorer.types.supported_savings_plans_type
    import capo_cost_explorer.types.tag_key
    import capo_cost_explorer.types.tag_resource_request
    import capo_cost_explorer.types.tag_resource_response
    import capo_cost_explorer.types.term_in_years
    import capo_cost_explorer.types.total_impact_filter
    import capo_cost_explorer.types.untag_resource_request
    import capo_cost_explorer.types.untag_resource_response
    import capo_cost_explorer.types.update_anomaly_monitor_request
    import capo_cost_explorer.types.update_anomaly_monitor_response
    import capo_cost_explorer.types.update_anomaly_subscription_request
    import capo_cost_explorer.types.update_anomaly_subscription_response
    import capo_cost_explorer.types.update_cost_allocation_tags_status_request
    import capo_cost_explorer.types.update_cost_allocation_tags_status_response
    import capo_cost_explorer.types.update_cost_category_definition_request
    import capo_cost_explorer.types.update_cost_category_definition_response
    import capo_cost_explorer.types.usage_services
    import capo_cost_explorer.types.values
    import capo_cost_explorer.types.zoned_date_time


class AsyncCostExplorerClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncCostExplorerClient:
    """A client for the ``CostExplorer`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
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
        self._config = AsyncCostExplorerClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncCostExplorerClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def create_anomaly_monitor(
        self,
        *,
        anomaly_monitor: "capo_cost_explorer.types.anomaly_monitor.AnomalyMonitor",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        resource_tags: Optional[
            "capo_cost_explorer.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_cost_explorer.types.create_anomaly_monitor_response.CreateAnomalyMonitorResponse":
        """<p>Creates a new cost anomaly detection monitor with the requested type and monitor specification. </p>

        Args:
            anomaly_monitor (capo_cost_explorer.types.anomaly_monitor.AnomalyMonitor): <p>The cost anomaly detection monitor object that you want to create.</p>
            resource_tags (list[capo_cost_explorer.types.resource_tag.ResourceTag], optional): <p>An optional list of tags to associate with the specified <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalyMonitor.html"> <code>AnomalyMonitor</code> </a>. You can use resource tags to control access to your <code>monitor</code> using IAM policies.</p> <p>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:</p> <ul> <li> <p>Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use</p> </li> <li> <p>The maximum length of a key is 128 characters</p> </li> <li> <p>The maximum length of a value is 256 characters</p> </li> <li> <p>Keys and values can only contain alphanumeric characters, spaces, and any of the following: <code>_.:/=+@-</code> </p> </li> <li> <p>Keys and values are case sensitive</p> </li> <li> <p>Keys and values are trimmed for any leading or trailing whitespaces</p> </li> <li> <p>Don’t use <code>aws:</code> as a prefix for your keys. This prefix is reserved for Amazon Web Services use</p> </li> </ul>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.create_anomaly_monitor_request.CreateAnomalyMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.create_anomaly_monitor_response.CreateAnomalyMonitorResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.create_anomaly_monitor

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.create_anomaly_monitor.async_create_anomaly_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAnomalyMonitor")
        )
        input_: capo_cost_explorer.types.create_anomaly_monitor_request.CreateAnomalyMonitorRequest = {
            "anomaly_monitor": anomaly_monitor
        }
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_anomaly_subscription(
        self,
        *,
        anomaly_subscription: "capo_cost_explorer.types.anomaly_subscription.AnomalySubscription",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        resource_tags: Optional[
            "capo_cost_explorer.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_cost_explorer.types.create_anomaly_subscription_response.CreateAnomalySubscriptionResponse":
        """<p>Adds an alert subscription to a cost anomaly detection monitor. You can use each subscription to define subscribers with email or SNS notifications. Email subscribers can set an absolute or percentage threshold and a time frequency for receiving notifications. </p>

        Args:
            anomaly_subscription (capo_cost_explorer.types.anomaly_subscription.AnomalySubscription): <p>The cost anomaly subscription object that you want to create. </p>
            resource_tags (list[capo_cost_explorer.types.resource_tag.ResourceTag], optional): <p>An optional list of tags to associate with the specified <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_AnomalySubscription.html"> <code>AnomalySubscription</code> </a>. You can use resource tags to control access to your <code>subscription</code> using IAM policies.</p> <p>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:</p> <ul> <li> <p>Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use</p> </li> <li> <p>The maximum length of a key is 128 characters</p> </li> <li> <p>The maximum length of a value is 256 characters</p> </li> <li> <p>Keys and values can only contain alphanumeric characters, spaces, and any of the following: <code>_.:/=+@-</code> </p> </li> <li> <p>Keys and values are case sensitive</p> </li> <li> <p>Keys and values are trimmed for any leading or trailing whitespaces</p> </li> <li> <p>Don’t use <code>aws:</code> as a prefix for your keys. This prefix is reserved for Amazon Web Services use</p> </li> </ul>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_monitor_exception.UnknownMonitorException: <p>The cost anomaly monitor does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.create_anomaly_subscription_request.CreateAnomalySubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.create_anomaly_subscription_response.CreateAnomalySubscriptionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.create_anomaly_subscription

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.create_anomaly_subscription.async_create_anomaly_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAnomalySubscription")
        )
        input_: capo_cost_explorer.types.create_anomaly_subscription_request.CreateAnomalySubscriptionRequest = {
            "anomaly_subscription": anomaly_subscription
        }
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_cost_category_definition(
        self,
        *,
        name: "capo_cost_explorer.types.cost_category_name.CostCategoryName",
        rule_version: "capo_cost_explorer.types.cost_category_rule_version.CostCategoryRuleVersion",
        rules: "capo_cost_explorer.types.cost_category_rules_list.CostCategoryRulesList",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        effective_start: Optional[
            "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
        ] = None,
        default_value: Optional[
            "capo_cost_explorer.types.cost_category_value.CostCategoryValue"
        ] = None,
        split_charge_rules: Optional[
            "capo_cost_explorer.types.cost_category_split_charge_rules_list.CostCategorySplitChargeRulesList"
        ] = None,
        resource_tags: Optional[
            "capo_cost_explorer.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_cost_explorer.types.create_cost_category_definition_response.CreateCostCategoryDefinitionResponse":
        """<p>Creates a new cost category with the requested name and rules.</p>

        Args:
            effective_start (str, optional): <p>The cost category's effective start date. It can only be a billing start date (first day of the month). If the date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or in the future.</p>
            rules (list[capo_cost_explorer.types.cost_category_rule.CostCategoryRule]): <p>The cost category rules used to categorize costs. For more information, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html">CostCategoryRule</a>.</p>
            split_charge_rules (list[capo_cost_explorer.types.cost_category_split_charge_rule.CostCategorySplitChargeRule], optional): <p> The split charge rules used to allocate your charges between your cost category values. </p>
            resource_tags (list[capo_cost_explorer.types.resource_tag.ResourceTag], optional): <p>An optional list of tags to associate with the specified <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategory.html"> <code>CostCategory</code> </a>. You can use resource tags to control access to your <code>cost category</code> using IAM policies.</p> <p>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:</p> <ul> <li> <p>Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use</p> </li> <li> <p>The maximum length of a key is 128 characters</p> </li> <li> <p>The maximum length of a value is 256 characters</p> </li> <li> <p>Keys and values can only contain alphanumeric characters, spaces, and any of the following: <code>_.:/=+@-</code> </p> </li> <li> <p>Keys and values are case sensitive</p> </li> <li> <p>Keys and values are trimmed for any leading or trailing whitespaces</p> </li> <li> <p>Don’t use <code>aws:</code> as a prefix for your keys. This prefix is reserved for Amazon Web Services use</p> </li> </ul>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.create_cost_category_definition_request.CreateCostCategoryDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.create_cost_category_definition_response.CreateCostCategoryDefinitionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.create_cost_category_definition

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.create_cost_category_definition.async_create_cost_category_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCostCategoryDefinition")
        )
        input_: capo_cost_explorer.types.create_cost_category_definition_request.CreateCostCategoryDefinitionRequest = {
            "name": name,
            "rule_version": rule_version,
            "rules": rules,
        }
        if effective_start is not None:
            input_["effective_start"] = effective_start
        if default_value is not None:
            input_["default_value"] = default_value
        if split_charge_rules is not None:
            input_["split_charge_rules"] = split_charge_rules
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_anomaly_monitor(
        self,
        *,
        monitor_arn: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.delete_anomaly_monitor_response.DeleteAnomalyMonitorResponse":
        """<p>Deletes a cost anomaly monitor. </p>

        Args:
            monitor_arn (str): <p>The unique identifier of the cost anomaly monitor that you want to delete. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_monitor_exception.UnknownMonitorException: <p>The cost anomaly monitor does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.delete_anomaly_monitor_request.DeleteAnomalyMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.delete_anomaly_monitor_response.DeleteAnomalyMonitorResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.delete_anomaly_monitor

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.delete_anomaly_monitor.async_delete_anomaly_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAnomalyMonitor")
        )
        input_: capo_cost_explorer.types.delete_anomaly_monitor_request.DeleteAnomalyMonitorRequest = {
            "monitor_arn": monitor_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_anomaly_subscription(
        self,
        *,
        subscription_arn: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.delete_anomaly_subscription_response.DeleteAnomalySubscriptionResponse":
        """<p>Deletes a cost anomaly subscription. </p>

        Args:
            subscription_arn (str): <p>The unique identifier of the cost anomaly subscription that you want to delete. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_subscription_exception.UnknownSubscriptionException: <p>The cost anomaly subscription does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.delete_anomaly_subscription_request.DeleteAnomalySubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.delete_anomaly_subscription_response.DeleteAnomalySubscriptionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.delete_anomaly_subscription

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.delete_anomaly_subscription.async_delete_anomaly_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAnomalySubscription")
        )
        input_: capo_cost_explorer.types.delete_anomaly_subscription_request.DeleteAnomalySubscriptionRequest = {
            "subscription_arn": subscription_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_cost_category_definition(
        self,
        *,
        cost_category_arn: "capo_cost_explorer.types.arn.Arn",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.delete_cost_category_definition_response.DeleteCostCategoryDefinitionResponse":
        """<p>Deletes a cost category. Expenses from this month going forward will no longer be categorized with this cost category.</p>

        Args:
            cost_category_arn (str): <p>The unique identifier for your cost category. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.delete_cost_category_definition_request.DeleteCostCategoryDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.delete_cost_category_definition_response.DeleteCostCategoryDefinitionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.delete_cost_category_definition

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.delete_cost_category_definition.async_delete_cost_category_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCostCategoryDefinition")
        )
        input_: capo_cost_explorer.types.delete_cost_category_definition_request.DeleteCostCategoryDefinitionRequest = {
            "cost_category_arn": cost_category_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_cost_category_definition(
        self,
        *,
        cost_category_arn: "capo_cost_explorer.types.arn.Arn",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        effective_on: Optional[
            "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
        ] = None,
    ) -> "capo_cost_explorer.types.describe_cost_category_definition_response.DescribeCostCategoryDefinitionResponse":
        """<p>Returns the name, Amazon Resource Name (ARN), rules, definition, and effective dates of a cost category that's defined in the account.</p> <p>You have the option to use <code>EffectiveOn</code> to return a cost category that's active on a specific date. If there's no <code>EffectiveOn</code> specified, you see a Cost Category that's effective on the current date. If cost category is still effective, <code>EffectiveEnd</code> is omitted in the response. </p>

        Args:
            cost_category_arn (str): <p>The unique identifier for your cost category. </p>
            effective_on (str, optional): <p>The date when the cost category was effective. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.describe_cost_category_definition_request.DescribeCostCategoryDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.describe_cost_category_definition_response.DescribeCostCategoryDefinitionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.describe_cost_category_definition

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.describe_cost_category_definition.async_describe_cost_category_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeCostCategoryDefinition")
        )
        input_: capo_cost_explorer.types.describe_cost_category_definition_request.DescribeCostCategoryDefinitionRequest = {
            "cost_category_arn": cost_category_arn
        }
        if effective_on is not None:
            input_["effective_on"] = effective_on

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_anomalies(
        self,
        *,
        date_interval: "capo_cost_explorer.types.anomaly_date_interval.AnomalyDateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        monitor_arn: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        feedback: Optional[
            "capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType"
        ] = None,
        total_impact: Optional[
            "capo_cost_explorer.types.total_impact_filter.TotalImpactFilter"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "capo_cost_explorer.types.get_anomalies_response.GetAnomaliesResponse":
        """<p>Retrieves all of the cost anomalies detected on your account during the time period that's specified by the <code>DateInterval</code> object. Anomalies are available for up to 90 days.</p>

        Args:
            monitor_arn (str, optional): <p>Retrieves all of the cost anomalies detected for a specific cost anomaly monitor Amazon Resource Name (ARN). </p>
            date_interval (capo_cost_explorer.types.anomaly_date_interval.AnomalyDateInterval): <p>Assigns the start and end dates for retrieving cost anomalies. The returned anomaly object will have an <code>AnomalyEndDate</code> in the specified time range. </p>
            feedback (capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType, optional): <p>Filters anomaly results by the feedback field on the anomaly object. </p>
            total_impact (capo_cost_explorer.types.total_impact_filter.TotalImpactFilter, optional): <p>Filters anomaly results by the total impact field on the anomaly object. For example, you can filter anomalies <code>GREATER_THAN 200.00</code> to retrieve anomalies, with an estimated dollar impact greater than 200. </p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p>The number of entries a paginated response contains. </p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_anomalies_request.GetAnomaliesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_anomalies_response.GetAnomaliesResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_anomalies

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_anomalies.async_get_anomalies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAnomalies")
        )
        input_: capo_cost_explorer.types.get_anomalies_request.GetAnomaliesRequest = {
            "date_interval": date_interval
        }
        if monitor_arn is not None:
            input_["monitor_arn"] = monitor_arn
        if feedback is not None:
            input_["feedback"] = feedback
        if total_impact is not None:
            input_["total_impact"] = total_impact
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_anomalies(
        self,
        *,
        date_interval: "capo_cost_explorer.types.anomaly_date_interval.AnomalyDateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        monitor_arn: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        feedback: Optional[
            "capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType"
        ] = None,
        total_impact: Optional[
            "capo_cost_explorer.types.total_impact_filter.TotalImpactFilter"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.anomaly.Anomaly]":
        _token = next_page_token
        while True:
            _response = await self.get_anomalies(
                config_overrides=config_overrides,
                monitor_arn=monitor_arn,
                date_interval=date_interval,
                feedback=feedback,
                total_impact=total_impact,
                next_page_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("anomalies",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_anomaly_monitors(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        monitor_arn_list: Optional["capo_cost_explorer.types.values.Values"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "capo_cost_explorer.types.get_anomaly_monitors_response.GetAnomalyMonitorsResponse":
        """<p>Retrieves the cost anomaly monitor definitions for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs). </p>

        Args:
            monitor_arn_list (list[str], optional): <p>A list of cost anomaly monitor ARNs. </p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p>The number of entries that a paginated response contains. </p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_monitor_exception.UnknownMonitorException: <p>The cost anomaly monitor does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_anomaly_monitors_request.GetAnomalyMonitorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_anomaly_monitors_response.GetAnomalyMonitorsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_anomaly_monitors

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_anomaly_monitors.async_get_anomaly_monitors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAnomalyMonitors")
        )
        input_: capo_cost_explorer.types.get_anomaly_monitors_request.GetAnomalyMonitorsRequest = {}
        if monitor_arn_list is not None:
            input_["monitor_arn_list"] = monitor_arn_list
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_anomaly_monitors(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        monitor_arn_list: Optional["capo_cost_explorer.types.values.Values"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.anomaly_monitor.AnomalyMonitor]":
        _token = next_page_token
        while True:
            _response = await self.get_anomaly_monitors(
                config_overrides=config_overrides,
                monitor_arn_list=monitor_arn_list,
                next_page_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("anomaly_monitors",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_anomaly_subscriptions(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        subscription_arn_list: Optional[
            "capo_cost_explorer.types.values.Values"
        ] = None,
        monitor_arn: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "capo_cost_explorer.types.get_anomaly_subscriptions_response.GetAnomalySubscriptionsResponse":
        """<p>Retrieves the cost anomaly subscription objects for your account. You can filter using a list of cost anomaly monitor Amazon Resource Names (ARNs). </p>

        Args:
            subscription_arn_list (list[str], optional): <p>A list of cost anomaly subscription ARNs. </p>
            monitor_arn (str, optional): <p>Cost anomaly monitor ARNs. </p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p>The number of entries a paginated response contains. </p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_subscription_exception.UnknownSubscriptionException: <p>The cost anomaly subscription does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_anomaly_subscriptions_request.GetAnomalySubscriptionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_anomaly_subscriptions_response.GetAnomalySubscriptionsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_anomaly_subscriptions

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_anomaly_subscriptions.async_get_anomaly_subscriptions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAnomalySubscriptions")
        )
        input_: capo_cost_explorer.types.get_anomaly_subscriptions_request.GetAnomalySubscriptionsRequest = {}
        if subscription_arn_list is not None:
            input_["subscription_arn_list"] = subscription_arn_list
        if monitor_arn is not None:
            input_["monitor_arn"] = monitor_arn
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_anomaly_subscriptions(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        subscription_arn_list: Optional[
            "capo_cost_explorer.types.values.Values"
        ] = None,
        monitor_arn: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.page_size.PageSize"] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.anomaly_subscription.AnomalySubscription]":
        _token = next_page_token
        while True:
            _response = await self.get_anomaly_subscriptions(
                config_overrides=config_overrides,
                subscription_arn_list=subscription_arn_list,
                monitor_arn=monitor_arn,
                next_page_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("anomaly_subscriptions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_approximate_usage_records(
        self,
        *,
        granularity: "capo_cost_explorer.types.granularity.Granularity",
        approximation_dimension: "capo_cost_explorer.types.approximation_dimension.ApproximationDimension",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        services: Optional[
            "capo_cost_explorer.types.usage_services.UsageServices"
        ] = None,
    ) -> "capo_cost_explorer.types.get_approximate_usage_records_response.GetApproximateUsageRecordsResponse":
        """<p>Retrieves estimated usage records for hourly granularity or resource-level data at daily granularity.</p>

        Args:
            granularity (capo_cost_explorer.types.granularity.Granularity): <p>How granular you want the data to be. You can enable data at hourly or daily granularity.</p>
            services (list[str], optional): <p>The service metadata for the service or services you want to query. If not specified, all elements are returned.</p>
            approximation_dimension (capo_cost_explorer.types.approximation_dimension.ApproximationDimension): <p>The service to evaluate for the usage records. You can choose resource-level data at daily granularity, or hourly granularity with or without resource-level data.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_approximate_usage_records_request.GetApproximateUsageRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_approximate_usage_records_response.GetApproximateUsageRecordsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_approximate_usage_records

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_approximate_usage_records.async_get_approximate_usage_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApproximateUsageRecords")
        )
        input_: capo_cost_explorer.types.get_approximate_usage_records_request.GetApproximateUsageRecordsRequest = {
            "granularity": granularity,
            "approximation_dimension": approximation_dimension,
        }
        if services is not None:
            input_["services"] = services

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_commitment_purchase_analysis(
        self,
        *,
        analysis_id: "capo_cost_explorer.types.analysis_id.AnalysisId",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.get_commitment_purchase_analysis_response.GetCommitmentPurchaseAnalysisResponse":
        """<p>Retrieves a commitment purchase analysis result based on the <code>AnalysisId</code>.</p>

        Args:
            analysis_id (str): <p>The analysis ID that's associated with the commitment purchase analysis.</p>

        Raises:
            capo_cost_explorer.errors.analysis_not_found_exception.AnalysisNotFoundException: <p>The requested analysis can't be found.</p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_commitment_purchase_analysis_request.GetCommitmentPurchaseAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_commitment_purchase_analysis_response.GetCommitmentPurchaseAnalysisResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_commitment_purchase_analysis

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_commitment_purchase_analysis.async_get_commitment_purchase_analysis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCommitmentPurchaseAnalysis")
        )
        input_: capo_cost_explorer.types.get_commitment_purchase_analysis_request.GetCommitmentPurchaseAnalysisRequest = {
            "analysis_id": analysis_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cost_and_usage(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        granularity: "capo_cost_explorer.types.granularity.Granularity",
        metrics: "capo_cost_explorer.types.metric_names.MetricNames",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_and_usage_response.GetCostAndUsageResponse":
        """<p>Retrieves cost and usage metrics for your account. You can specify which cost and usage-related metric that you want the request to return. For example, you can specify <code>BlendedCosts</code> or <code>UsageQuantity</code>. You can also filter and group your data by various dimensions, such as <code>SERVICE</code> or <code>AZ</code>, in a specific time range. For a complete list of valid dimensions, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html">GetDimensionValues</a> operation. Management account in an organization in Organizations have access to all member accounts.</p> <p>For information about filter limitations, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-limits.html">Quotas and restrictions</a> in the <i>Billing and Cost Management User Guide</i>.</p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>Sets the start date and end date for retrieving Amazon Web Services costs. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity): <p>Sets the Amazon Web Services cost granularity to <code>MONTHLY</code> or <code>DAILY</code>, or <code>HOURLY</code>. If <code>Granularity</code> isn't set, the response object doesn't include the <code>Granularity</code>, either <code>MONTHLY</code> or <code>DAILY</code>, or <code>HOURLY</code>. </p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters Amazon Web Services costs by different dimensions. For example, you can specify <code>SERVICE</code> and <code>LINKED_ACCOUNT</code> and get the costs that are associated with that account's usage of that service. You can nest <code>Expression</code> objects to define any combination of dimension filters. For more information, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a>. </p> <p>Valid values for <code>MatchOptions</code> for <code>Dimensions</code> are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p> <p>Valid values for <code>MatchOptions</code> for <code>CostCategories</code>, <code>Tags</code>, and <code>ProductAttributes</code> are <code>EQUALS</code>, <code>ABSENT</code>, and <code>CASE_SENSITIVE</code>. Default values are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p> <p>You can filter by product attributes with or without grouping by them. If you filter or group by product attributes, the results include only the costs of supported services, and a <code>SERVICE</code> filter is optional. For more information, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html">ProductAttributeValues</a>.</p> <p>If you include a <code>SERVICE</code> filter, it must apply to the whole request: combine it with other filters by using <code>And</code>, and include it in every branch of an <code>Or</code>. A <code>SERVICE</code> filter inside <code>Not</code> doesn't meet this requirement, and the request fails with a <code>ValidationException</code>.</p>
            metrics (list[str]): <p>Which metrics are returned in the query. For more information about blended and unblended rates, see <a href="http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/">Why does the "blended" annotation appear on some line items in my bill?</a>. </p> <p>Valid values are <code>AmortizedCost</code>, <code>BlendedCost</code>, <code>NetAmortizedCost</code>, <code>NetUnblendedCost</code>, <code>NormalizedUsageAmount</code>, <code>UnblendedCost</code>, <code>UsageQuantity</code>, <code>BilledCost</code>, <code>ContractedCost</code>, <code>ListCost</code>, <code>PublicEquivalentBilledCost</code>, <code>PublicOnDemandCost</code>, and <code>EstimatedContractedCost</code>. </p> <p> <code>BilledCost</code>, <code>ContractedCost</code>, <code>ListCost</code>, <code>PublicEquivalentBilledCost</code>, and <code>PublicOnDemandCost</code> are cost analytics metrics. They use the same definitions as the cost analytics columns in Cost and Usage Report (CUR) 2.0.</p> <p> <code>EstimatedContractedCost</code> is supported only in requests that filter on an artificial intelligence (AI) usage type group with the <code>USAGE_TYPE_GROUP</code> dimension, such as <code>Bedrock: Inference Model (Token)</code>. These requests can use only the <code>PublicOnDemandCost</code>, <code>EstimatedContractedCost</code>, and <code>UsageQuantity</code> metrics.</p> <note> <p>If you return the <code>UsageQuantity</code> metric, the service aggregates all usage numbers without taking into account the units. For example, if you aggregate <code>usageQuantity</code> across all of Amazon EC2, the results aren't meaningful because Amazon EC2 compute hours and data transfer are measured in different units (for example, hours and GB). To get more meaningful <code>UsageQuantity</code> metrics, filter by <code>UsageType</code> or <code>UsageTypeGroups</code>. </p> </note> <p> <code>Metrics</code> is required for <code>GetCostAndUsage</code> requests.</p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group Amazon Web Services costs using up to two different groups, either dimensions, tag keys, cost categories, product attributes, or any two group by types.</p> <p>Valid values for the <code>DIMENSION</code> type are <code>AZ</code>, <code>INSTANCE_TYPE</code>, <code>LEGAL_ENTITY_NAME</code>, <code>INVOICING_ENTITY</code>, <code>LINKED_ACCOUNT</code>, <code>OPERATION</code>, <code>PLATFORM</code>, <code>PURCHASE_TYPE</code>, <code>SERVICE</code>, <code>TENANCY</code>, <code>RECORD_TYPE</code>, and <code>USAGE_TYPE</code>.</p> <p>In requests that filter on an AI usage type group, the <code>DIMENSION</code> type also accepts the following values:</p> <ul> <li> <p>IAM_PRINCIPAL – The IAM principal that made your AI requests.</p> </li> <li> <p>IDENTITY_CENTER_GROUP – The IAM Identity Center group ID on your AI usage.</p> </li> <li> <p>IDENTITY_CENTER_USER – The IAM Identity Center user ID on your AI usage.</p> </li> </ul> <p>These requests support only one group. For more information about these values, see <code>Context</code> in <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html">GetDimensionValues</a>.</p> <p>When you group by the <code>TAG</code> type and include a valid tag key, you get all tag values, including empty strings.</p> <p>To group by the <code>PRODUCT_ATTRIBUTE</code> type, set <code>Key</code> to a product attribute key, such as <code>model</code>. For the keys of each supported service, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html">ProductAttributeValues</a>. The results include only the costs of supported services, and if you have no such costs, the response contains no groups.</p> <p>In the response, each group key has the format <code>key$value</code>, for example, <code>model$Claude Sonnet 5</code>. Costs that have no value for the key are in the group <code>key$</code>, for example, <code>model$</code>. Remove the <code>key$</code> prefix before you use a value in a <code>ProductAttributes</code> filter. Keys are case-sensitive: if you group by a key that doesn't exist, such as <code>Model</code>, all of your costs of supported services are in the group <code>Model$</code>.</p>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>

        Raises:
            capo_cost_explorer.errors.bill_expiration_exception.BillExpirationException: <p>The requested report expired. Update the date interval and try again.</p>
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.request_changed_exception.RequestChangedException: <p>Your request parameters changed between pages. Try again with the old parameters or without a pagination token.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_and_usage_request.GetCostAndUsageRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_and_usage_response.GetCostAndUsageResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage.async_get_cost_and_usage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostAndUsage")
        )
        input_: capo_cost_explorer.types.get_cost_and_usage_request.GetCostAndUsageRequest = {
            "time_period": time_period,
            "granularity": granularity,
            "metrics": metrics,
        }
        if filter is not None:
            input_["filter"] = filter
        if group_by is not None:
            input_["group_by"] = group_by
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cost_and_usage_comparisons(
        self,
        *,
        baseline_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        comparison_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric_for_comparison: "capo_cost_explorer.types.metric_name.MetricName",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_and_usage_comparisons_max_results.CostAndUsageComparisonsMaxResults"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_and_usage_comparisons_response.GetCostAndUsageComparisonsResponse":
        """<p>Retrieves cost and usage comparisons for your account between two periods within the last 13 months. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.</p>

        Args:
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            baseline_time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The reference time period for comparison. This time period serves as the baseline against which other cost and usage data will be compared. The interval must start and end on the first day of a month, with a duration of exactly one month.</p>
            comparison_time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The comparison time period for analysis. This time period's cost and usage data will be compared against the baseline time period. The interval must start and end on the first day of a month, with a duration of exactly one month.</p>
            metric_for_comparison (str): <p>The cost and usage metric to compare. Valid values are <code>AmortizedCost</code>, <code>BlendedCost</code>, <code>NetAmortizedCost</code>, <code>NetUnblendedCost</code>, <code>NormalizedUsageAmount</code>, <code>UnblendedCost</code>, and <code>UsageQuantity</code>.</p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group results using the attributes <code>DIMENSION</code>, <code>TAG</code>, and <code>COST_CATEGORY</code>. </p>
            max_results (int, optional): <p>The maximum number of results that are returned for the request.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of paginated results.</p>

        Raises:
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_and_usage_comparisons_request.GetCostAndUsageComparisonsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_and_usage_comparisons_response.GetCostAndUsageComparisonsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage_comparisons

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage_comparisons.async_get_cost_and_usage_comparisons(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostAndUsageComparisons")
        )
        input_: capo_cost_explorer.types.get_cost_and_usage_comparisons_request.GetCostAndUsageComparisonsRequest = {
            "baseline_time_period": baseline_time_period,
            "comparison_time_period": comparison_time_period,
            "metric_for_comparison": metric_for_comparison,
        }
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if filter is not None:
            input_["filter"] = filter
        if group_by is not None:
            input_["group_by"] = group_by
        if max_results is not None:
            input_["max_results"] = max_results
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_cost_and_usage_comparisons(
        self,
        *,
        baseline_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        comparison_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric_for_comparison: "capo_cost_explorer.types.metric_name.MetricName",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_and_usage_comparisons_max_results.CostAndUsageComparisonsMaxResults"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.cost_and_usage_comparison.CostAndUsageComparison]":
        _token = next_page_token
        while True:
            _response = await self.get_cost_and_usage_comparisons(
                config_overrides=config_overrides,
                billing_view_arn=billing_view_arn,
                baseline_time_period=baseline_time_period,
                comparison_time_period=comparison_time_period,
                metric_for_comparison=metric_for_comparison,
                filter=filter,
                group_by=group_by,
                max_results=max_results,
                next_page_token=_token,
            )
            _page = _resolve_path(_response, ("cost_and_usage_comparisons",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_cost_and_usage_with_resources(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        granularity: "capo_cost_explorer.types.granularity.Granularity",
        filter: "capo_cost_explorer.types.expression.Expression",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        metrics: Optional["capo_cost_explorer.types.metric_names.MetricNames"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_and_usage_with_resources_response.GetCostAndUsageWithResourcesResponse":
        """<p>Retrieves cost and usage metrics with resources for your account. You can specify which cost and usage-related metric, such as <code>BlendedCosts</code> or <code>UsageQuantity</code>, that you want the request to return. You can also filter and group your data by various dimensions, such as <code>SERVICE</code> or <code>AZ</code>, in a specific time range. For a complete list of valid dimensions, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetDimensionValues.html">GetDimensionValues</a> operation. Management account in an organization in Organizations have access to all member accounts.</p> <p>Hourly granularity is only available for EC2-Instances (Elastic Compute Cloud) resource-level data. All other resource-level data is available at daily granularity.</p> <note> <p>This is an opt-in only feature. You can enable this feature from the Cost Explorer Settings page. For information about how to access the Settings page, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ce-access.html">Controlling Access for Cost Explorer</a> in the <i>Billing and Cost Management User Guide</i>.</p> </note>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>Sets the start and end dates for retrieving Amazon Web Services costs. The range must be within the last 14 days (the start date cannot be earlier than 14 days ago). The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity): <p>Sets the Amazon Web Services cost granularity to <code>MONTHLY</code>, <code>DAILY</code>, or <code>HOURLY</code>. If <code>Granularity</code> isn't set, the response object doesn't include the <code>Granularity</code>, <code>MONTHLY</code>, <code>DAILY</code>, or <code>HOURLY</code>. </p>
            filter (capo_cost_explorer.types.expression.Expression): <p>Filters Amazon Web Services costs by different dimensions. For example, you can specify <code>SERVICE</code> and <code>LINKED_ACCOUNT</code> and get the costs that are associated with that account's usage of that service. You can nest <code>Expression</code> objects to define any combination of dimension filters. For more information, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a>. </p> <p>The <code>GetCostAndUsageWithResources</code> operation requires that you either group by or filter by a <code>ResourceId</code>. Resource-level data is available for the services that you opt in to in Cost Management Console preferences.</p> <p>Valid values for <code>MatchOptions</code> for <code>Dimensions</code> are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p> <p>Valid values for <code>MatchOptions</code> for <code>CostCategories</code>, <code>Tags</code>, and <code>ProductAttributes</code> are <code>EQUALS</code>, <code>ABSENT</code>, and <code>CASE_SENSITIVE</code>. Default values are <code>EQUALS</code> and <code>CASE_SENSITIVE</code>.</p> <p>If you filter or group by product attributes, the <code>SERVICE</code> filter rules are the same as for <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetCostAndUsage.html">GetCostAndUsage</a>.</p>
            metrics (list[str], optional): <p>Which metrics are returned in the query. For more information about blended and unblended rates, see <a href="http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/">Why does the "blended" annotation appear on some line items in my bill?</a>. </p> <p>Valid values are <code>AmortizedCost</code>, <code>BlendedCost</code>, <code>NetAmortizedCost</code>, <code>NetUnblendedCost</code>, <code>NormalizedUsageAmount</code>, <code>UnblendedCost</code>, <code>UsageQuantity</code>, <code>BilledCost</code>, <code>ContractedCost</code>, <code>ListCost</code>, <code>PublicEquivalentBilledCost</code>, and <code>PublicOnDemandCost</code>. </p> <p> <code>BilledCost</code>, <code>ContractedCost</code>, <code>ListCost</code>, <code>PublicEquivalentBilledCost</code>, and <code>PublicOnDemandCost</code> are cost analytics metrics. They use the same definitions as the cost analytics columns in Cost and Usage Report (CUR) 2.0.</p> <note> <p>If you return the <code>UsageQuantity</code> metric, the service aggregates all usage numbers without taking the units into account. For example, if you aggregate <code>usageQuantity</code> across all of Amazon EC2, the results aren't meaningful because Amazon EC2 compute hours and data transfer are measured in different units (for example, hour or GB). To get more meaningful <code>UsageQuantity</code> metrics, filter by <code>UsageType</code> or <code>UsageTypeGroups</code>. </p> </note> <p> <code>Metrics</code> is required for <code>GetCostAndUsageWithResources</code> requests.</p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group Amazon Web Services costs using up to two different groups: <code>DIMENSION</code>, <code>TAG</code>, <code>COST_CATEGORY</code>, and <code>PRODUCT_ATTRIBUTE</code>.</p> <p> <code>PRODUCT_ATTRIBUTE</code> groups work the same way as in <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_GetCostAndUsage.html">GetCostAndUsage</a>. A <code>PRODUCT_ATTRIBUTE</code> group or a <code>ProductAttributes</code> filter doesn't meet the requirement to group by or filter by a <code>ResourceId</code>.</p>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>

        Raises:
            capo_cost_explorer.errors.bill_expiration_exception.BillExpirationException: <p>The requested report expired. Update the date interval and try again.</p>
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.request_changed_exception.RequestChangedException: <p>Your request parameters changed between pages. Try again with the old parameters or without a pagination token.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_and_usage_with_resources_request.GetCostAndUsageWithResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_and_usage_with_resources_response.GetCostAndUsageWithResourcesResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage_with_resources

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_and_usage_with_resources.async_get_cost_and_usage_with_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostAndUsageWithResources")
        )
        input_: capo_cost_explorer.types.get_cost_and_usage_with_resources_request.GetCostAndUsageWithResourcesRequest = {
            "time_period": time_period,
            "granularity": granularity,
            "filter": filter,
        }
        if metrics is not None:
            input_["metrics"] = metrics
        if group_by is not None:
            input_["group_by"] = group_by
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cost_categories(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        search_string: Optional[
            "capo_cost_explorer.types.search_string.SearchString"
        ] = None,
        cost_category_name: Optional[
            "capo_cost_explorer.types.cost_category_name.CostCategoryName"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definitions.SortDefinitions"
        ] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_categories_response.GetCostCategoriesResponse":
        """<p>Retrieves an array of cost category names and values incurred cost.</p> <note> <p>If some cost category names and values are not associated with any cost, they will not be returned by this API.</p> </note>

        Args:
            search_string (str, optional): <p>The value that you want to search the filter values for.</p> <p>If you don't specify a <code>CostCategoryName</code>, <code>SearchString</code> is used to filter cost category names that match the <code>SearchString</code> pattern. If you specify a <code>CostCategoryName</code>, <code>SearchString</code> is used to filter cost category values that match the <code>SearchString</code> pattern.</p>
            sort_by (list[capo_cost_explorer.types.sort_definition.SortDefinition], optional): <p>The value that you sort the data by.</p> <p>The key represents the cost and usage metrics. The following values are supported:</p> <ul> <li> <p> <code>BlendedCost</code> </p> </li> <li> <p> <code>UnblendedCost</code> </p> </li> <li> <p> <code>AmortizedCost</code> </p> </li> <li> <p> <code>NetAmortizedCost</code> </p> </li> <li> <p> <code>NetUnblendedCost</code> </p> </li> <li> <p> <code>UsageQuantity</code> </p> </li> <li> <p> <code>NormalizedUsageAmount</code> </p> </li> <li> <p> <code>BilledCost</code> </p> </li> <li> <p> <code>ContractedCost</code> </p> </li> <li> <p> <code>ListCost</code> </p> </li> <li> <p> <code>PublicEquivalentBilledCost</code> </p> </li> <li> <p> <code>PublicOnDemandCost</code> </p> </li> </ul> <p>The supported key values for the <code>SortOrder</code> value are <code>ASCENDING</code> and <code>DESCENDING</code>.</p> <p>When you use the <code>SortBy</code> value, the <code>NextPageToken</code> and <code>SearchString</code> key values aren't supported.</p>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            max_results (int, optional): <p>The maximum number of objects that are returned for this request. If <code>MaxResults</code> isn't specified with the <code>SortBy</code> value, the request returns 1000 results as the default value for this parameter.</p> <p>You can use this field only when you specify the <code>SortBy</code> value in the request. If you specify a nonzero <code>MaxResults</code> without <code>SortBy</code>, the request fails with a <code>ValidationException</code>.</p> <p>For <code>GetCostCategories</code>, MaxResults has an upper quota of 1000.</p>
            next_page_token (str, optional): <p>If the number of objects that are still available for retrieval exceeds the quota, Amazon Web Services returns a NextPageToken value in the response. To retrieve the next batch of objects, provide the NextPageToken from the previous call in your next request.</p>

        Raises:
            capo_cost_explorer.errors.bill_expiration_exception.BillExpirationException: <p>The requested report expired. Update the date interval and try again.</p>
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.request_changed_exception.RequestChangedException: <p>Your request parameters changed between pages. Try again with the old parameters or without a pagination token.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_categories_request.GetCostCategoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_categories_response.GetCostCategoriesResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_categories

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_categories.async_get_cost_categories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostCategories")
        )
        input_: capo_cost_explorer.types.get_cost_categories_request.GetCostCategoriesRequest = {
            "time_period": time_period
        }
        if search_string is not None:
            input_["search_string"] = search_string
        if cost_category_name is not None:
            input_["cost_category_name"] = cost_category_name
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cost_comparison_drivers(
        self,
        *,
        baseline_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        comparison_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric_for_comparison: "capo_cost_explorer.types.metric_name.MetricName",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_comparison_drivers_max_results.CostComparisonDriversMaxResults"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_comparison_drivers_response.GetCostComparisonDriversResponse":
        """<p>Retrieves key factors driving cost changes between two time periods within the last 13 months, such as usage changes, discount changes, and commitment-based savings. If you have enabled multi-year data at monthly granularity, you can go back up to 38 months.</p>

        Args:
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            baseline_time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The reference time period for comparison. This time period serves as the baseline against which other cost and usage data will be compared. The interval must start and end on the first day of a month, with a duration of exactly one month.</p>
            comparison_time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The comparison time period for analysis. This time period's cost and usage data will be compared against the baseline time period. The interval must start and end on the first day of a month, with a duration of exactly one month.</p>
            metric_for_comparison (str): <p>The cost and usage metric to compare. Valid values are <code>AmortizedCost</code>, <code>BlendedCost</code>, <code>NetAmortizedCost</code>, <code>NetUnblendedCost</code>, <code>NormalizedUsageAmount</code>, <code>UnblendedCost</code>, and <code>UsageQuantity</code>.</p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group results using the attributes <code>DIMENSION</code>, <code>TAG</code>, and <code>COST_CATEGORY</code>. Note that <code>SERVICE</code> and <code>USAGE_TYPE</code> dimensions are automatically included in the cost comparison drivers analysis.</p>
            max_results (int, optional): <p>The maximum number of results that are returned for the request.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of paginated results.</p>

        Raises:
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_comparison_drivers_request.GetCostComparisonDriversRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_comparison_drivers_response.GetCostComparisonDriversResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_comparison_drivers

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_comparison_drivers.async_get_cost_comparison_drivers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostComparisonDrivers")
        )
        input_: capo_cost_explorer.types.get_cost_comparison_drivers_request.GetCostComparisonDriversRequest = {
            "baseline_time_period": baseline_time_period,
            "comparison_time_period": comparison_time_period,
            "metric_for_comparison": metric_for_comparison,
        }
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if filter is not None:
            input_["filter"] = filter
        if group_by is not None:
            input_["group_by"] = group_by
        if max_results is not None:
            input_["max_results"] = max_results
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_cost_comparison_drivers(
        self,
        *,
        baseline_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        comparison_time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric_for_comparison: "capo_cost_explorer.types.metric_name.MetricName",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_comparison_drivers_max_results.CostComparisonDriversMaxResults"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.cost_comparison_driver.CostComparisonDriver]":
        _token = next_page_token
        while True:
            _response = await self.get_cost_comparison_drivers(
                config_overrides=config_overrides,
                billing_view_arn=billing_view_arn,
                baseline_time_period=baseline_time_period,
                comparison_time_period=comparison_time_period,
                metric_for_comparison=metric_for_comparison,
                filter=filter,
                group_by=group_by,
                max_results=max_results,
                next_page_token=_token,
            )
            _page = _resolve_path(_response, ("cost_comparison_drivers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_cost_forecast(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric: "capo_cost_explorer.types.metric.Metric",
        granularity: "capo_cost_explorer.types.granularity.Granularity",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        prediction_interval_level: Optional[
            "capo_cost_explorer.types.prediction_interval_level.PredictionIntervalLevel"
        ] = None,
    ) -> "capo_cost_explorer.types.get_cost_forecast_response.GetCostForecastResponse":
        """<p>Retrieves a forecast for how much Amazon Web Services predicts that you will spend over the forecast time period that you select, based on your past costs. </p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The period of time that you want the forecast to cover. The start date must be equal to or no later than the current date to avoid a validation error.</p>
            metric (capo_cost_explorer.types.metric.Metric): <p>Which metric Cost Explorer uses to create your forecast. For more information about blended and unblended rates, see <a href="http://aws.amazon.com/premiumsupport/knowledge-center/blended-rates-intro/">Why does the "blended" annotation appear on some line items in my bill?</a>. </p> <p>Valid values for a <code>GetCostForecast</code> call are the following:</p> <ul> <li> <p>AMORTIZED_COST</p> </li> <li> <p>BLENDED_COST</p> </li> <li> <p>NET_AMORTIZED_COST</p> </li> <li> <p>NET_UNBLENDED_COST</p> </li> <li> <p>UNBLENDED_COST</p> </li> </ul>
            granularity (capo_cost_explorer.types.granularity.Granularity): <p>How granular you want the forecast to be. You can get 3 months of <code>DAILY</code> forecasts or 18 months of <code>MONTHLY</code> forecasts.</p> <p>The <code>GetCostForecast</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>The filters that you want to use to filter your forecast. The <code>GetCostForecast</code> API supports filtering by the following dimensions:</p> <ul> <li> <p> <code>AZ</code> </p> </li> <li> <p> <code>INSTANCE_TYPE</code> </p> </li> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>OPERATION</code> </p> </li> <li> <p> <code>PURCHASE_TYPE</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>SERVICE</code> </p> </li> <li> <p> <code>USAGE_TYPE</code> </p> </li> <li> <p> <code>USAGE_TYPE_GROUP</code> </p> </li> <li> <p> <code>RECORD_TYPE</code> </p> </li> <li> <p> <code>OPERATING_SYSTEM</code> </p> </li> <li> <p> <code>TENANCY</code> </p> </li> <li> <p> <code>SCOPE</code> </p> </li> <li> <p> <code>PLATFORM</code> </p> </li> <li> <p> <code>SUBSCRIPTION_ID</code> </p> </li> <li> <p> <code>LEGAL_ENTITY_NAME</code> </p> </li> <li> <p> <code>DEPLOYMENT_OPTION</code> </p> </li> <li> <p> <code>DATABASE_ENGINE</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> <li> <p> <code>BILLING_ENTITY</code> </p> </li> <li> <p> <code>RESERVATION_ID</code> </p> </li> <li> <p> <code>SAVINGS_PLAN_ARN</code> </p> </li> </ul>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            prediction_interval_level (int, optional): <p>Cost Explorer always returns the mean forecast as a single point. You can request a prediction interval around the mean by specifying a confidence level. The higher the confidence level, the more confident Cost Explorer is about the actual value falling in the prediction interval. Higher confidence levels result in wider prediction intervals.</p>

        Raises:
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_cost_forecast_request.GetCostForecastRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_cost_forecast_response.GetCostForecastResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_cost_forecast

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_cost_forecast.async_get_cost_forecast(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostForecast")
        )
        input_: capo_cost_explorer.types.get_cost_forecast_request.GetCostForecastRequest = {
            "time_period": time_period,
            "metric": metric,
            "granularity": granularity,
        }
        if filter is not None:
            input_["filter"] = filter
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if prediction_interval_level is not None:
            input_["prediction_interval_level"] = prediction_interval_level

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_dimension_values(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        dimension: "capo_cost_explorer.types.dimension.Dimension",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        search_string: Optional[
            "capo_cost_explorer.types.search_string.SearchString"
        ] = None,
        dimension_key: Optional[
            "capo_cost_explorer.types.dimension_key.DimensionKey"
        ] = None,
        context: Optional["capo_cost_explorer.types.context.Context"] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definitions.SortDefinitions"
        ] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_dimension_values_response.GetDimensionValuesResponse":
        """<p>Retrieves all available filter values for a specified filter over a period of time. You can search the dimension values for an arbitrary string. </p>

        Args:
            search_string (str, optional): <p>The value that you want to search the filter values for.</p>
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The start date and end date for retrieving the dimension values. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>.</p>
            dimension (capo_cost_explorer.types.dimension.Dimension): <p>The name of the dimension. Each <code>Dimension</code> is available for a different <code>Context</code>. For more information, see <code>Context</code>. <code>LINK_ACCOUNT_NAME</code> and <code>SERVICE_CODE</code> can only be used in <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/AAPI_CostCategoryRule.html">CostCategoryRule</a>. </p> <p> <code>PRODUCT_ATTRIBUTE</code> returns the product attribute keys that are available for your costs of supported services, or the values of the key that you specify in <code>DimensionKey</code>. <code>PRODUCT_ATTRIBUTE</code> is supported only in the <code>COST_AND_USAGE</code> context.</p> <p> <code>IAM_PRINCIPAL</code>, <code>IDENTITY_CENTER_GROUP</code>, and <code>IDENTITY_CENTER_USER</code> return values from your artificial intelligence (AI) usage only.</p>
            dimension_key (str, optional): <p>The product attribute key to return values for, such as <code>model</code>. If you omit <code>DimensionKey</code> or set it to an empty string, the response lists the product attribute keys that are available for your costs of supported services instead. For the supported services, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ProductAttributeValues.html">ProductAttributeValues</a>.</p> <p>If you specify a key, the response lists the values of that key. If some of your costs have no value for the key, the response includes an empty-string value. Keys are case-sensitive, and a key that doesn't exist returns no values other than an empty string.</p> <p>You can specify <code>DimensionKey</code> only when <code>Dimension</code> is <code>PRODUCT_ATTRIBUTE</code>. If you also specify <code>SortBy</code>, <code>DimensionKey</code> is required. As a result, you can't list product attribute keys when you use <code>SortBy</code>.</p>
            context (capo_cost_explorer.types.context.Context, optional): <p>The context for the call to <code>GetDimensionValues</code>. This can be <code>COST_AND_USAGE</code>, <code>RESERVATIONS</code>, or <code>SAVINGS_PLANS</code>. The default value is <code>COST_AND_USAGE</code>. If the context is set to <code>RESERVATIONS</code>, the resulting dimension values can be used in the <code>GetReservationUtilization</code> operation. <code>GetReservationCoverage</code> filters match cost and usage data, so use <code>COST_AND_USAGE</code> values for them. If the context is set to <code>SAVINGS_PLANS</code>, the resulting dimension values can be used in the <code>GetSavingsPlansUtilization</code> and <code>GetSavingsPlansUtilizationDetails</code> operations. If the context is set to <code>COST_AND_USAGE</code>, the resulting dimension values can be used in the <code>GetCostAndUsage</code> operation.</p> <p>If you set the context to <code>COST_AND_USAGE</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>AZ - The Availability Zone. An example is <code>us-east-1a</code>.</p> </li> <li> <p>BILLING_ENTITY - The Amazon Web Services seller that your account is with. Possible values are the following:</p> <p>- Amazon Web Services(Amazon Web Services): The entity that sells Amazon Web Services services.</p> <p>- AISPL (Amazon Internet Services Pvt. Ltd.): The local Indian entity that's an acting reseller for Amazon Web Services services in India.</p> <p>- Amazon Web Services Marketplace: The entity that supports the sale of solutions that are built on Amazon Web Services by third-party software providers.</p> </li> <li> <p>CACHE_ENGINE - The Amazon ElastiCache engine. Examples are <code>Redis</code>, <code>Valkey</code>, and <code>Memcached</code>.</p> </li> <li> <p>DEPLOYMENT_OPTION - The scope of Amazon Relational Database Service deployments. Examples are <code>Single-AZ</code> and <code>Multi-AZ</code>.</p> </li> <li> <p>DATABASE_ENGINE - The Amazon Relational Database Service database engine. Examples are <code>Aurora MySQL</code>, <code>Aurora PostgreSQL</code>, and <code>MySQL</code>.</p> </li> <li> <p>INSTANCE_TYPE - The type of Amazon EC2 instance. An example is <code>m4.xlarge</code>.</p> </li> <li> <p>INSTANCE_TYPE_FAMILY - A family of instance types optimized to fit different use cases. The value is the family code, such as <code>m5</code> or <code>c6g</code> for Amazon EC2. The casing of the code follows each service's product catalog, for example <code>R6G</code> for Amazon Relational Database Service.</p> </li> <li> <p>INVOICING_ENTITY - The name of the entity that issues the Amazon Web Services invoice.</p> </li> <li> <p>LEGAL_ENTITY_NAME - The name of the organization that sells you Amazon Web Services services, such as Amazon Web Services.</p> </li> <li> <p>LINKED_ACCOUNT - The description in the attribute map that includes the full name of the member account. The value field contains the Amazon Web Services ID of the member account.</p> </li> <li> <p>OPERATING_SYSTEM - The operating system. Examples are <code>Linux/UNIX</code>, <code>Windows (Amazon VPC)</code>, and <code>Red Hat Enterprise Linux</code>.</p> </li> <li> <p>OPERATION - The action performed. Examples include <code>RunInstance</code> and <code>CreateBucket</code>.</p> </li> <li> <p>PLATFORM - The operating system or platform of the usage. Examples are <code>Linux/UNIX</code>, <code>Windows (Amazon VPC)</code>, and <code>Red Hat Enterprise Linux</code>.</p> </li> <li> <p>PRODUCT_ATTRIBUTE - The product attributes of supported services, such as the model provider or the model for Amazon Bedrock.</p> </li> <li> <p>PURCHASE_TYPE - The reservation type of the purchase that this usage is related to. Examples include <code>On Demand Instances</code>, <code>Standard Reserved Instances</code>, <code>Spot Instances</code>, and <code>Savings Plans</code>.</p> </li> <li> <p>RESERVATION_ID - The unique identifier for an Amazon Web Services Reservation Instance.</p> </li> <li> <p>SAVINGS_PLAN_ARN - The unique identifier for your Savings Plans.</p> </li> <li> <p>SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are <code>ComputeSavingsPlans</code> and <code>EC2InstanceSavingsPlans</code>.</p> </li> <li> <p>SERVICE - The Amazon Web Services service such as Amazon DynamoDB.</p> </li> <li> <p>TENANCY - The tenancy of a resource. Examples are <code>Shared</code>, <code>Dedicated</code>, and <code>Host</code>.</p> </li> <li> <p>USAGE_TYPE - The type of usage. An example is DataTransfer-In-Bytes. The response for the <code>GetDimensionValues</code> operation includes a unit attribute. Examples include GB and Hrs.</p> </li> <li> <p>USAGE_TYPE_GROUP - The grouping of common usage types. An example is Amazon EC2: CloudWatch – Alarms. The response for this operation includes a unit attribute.</p> </li> <li> <p>REGION - The Amazon Web Services Region.</p> </li> <li> <p>RECORD_TYPE - The different types of charges such as Reserved Instance (RI) fees, usage costs, tax refunds, and credits. Examples include <code>Usage</code>, <code>Credit</code>, <code>Tax</code>, <code>Recurring</code>, <code>Upfront</code>, and <code>Support</code>.</p> </li> <li> <p>RESOURCE_ID - The unique identifier of the resource. ResourceId is an opt-in feature that is available for the last 14 days, for the services that you opt in to in Cost Management Console preferences.</p> </li> <li> <p>IAM_PRINCIPAL – The IAM principal that made your AI requests. Cost Explorer removes the session name from an assumed role, and keeps it for an IAM Identity Center session.</p> </li> <li> <p>IDENTITY_CENTER_GROUP – The IAM Identity Center group ID on your AI usage. Your usage counts under every group that its IAM Identity Center user belongs to.</p> </li> <li> <p>IDENTITY_CENTER_USER – The IAM Identity Center user ID on your AI usage.</p> </li> </ul> <p>Dimension values are case-sensitive and must match exactly when you use them in a filter. Use <code>GetDimensionValues</code> to list the values that are available for your account.</p> <p>If you set the context to <code>RESERVATIONS</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>AZ - The Availability Zone. An example is <code>us-east-1a</code>.</p> </li> <li> <p>INSTANCE_TYPE - The type of Amazon EC2 instance. An example is <code>m4.xlarge</code>.</p> </li> <li> <p>INSTANCE_TYPE_FAMILY - The family of the instance type. An example is <code>m5</code>.</p> </li> <li> <p>LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The <code>name</code> attribute contains the full name of the member account.</p> </li> <li> <p>PLATFORM - The platform of the reservation. For Amazon EC2, examples are <code>Linux/UNIX</code>, <code>Windows</code>, and <code>Red Hat Enterprise Linux</code>. For Amazon Relational Database Service and Amazon ElastiCache, the value is the engine, such as <code>MySQL</code> or <code>Redis</code>. These values can differ from the <code>COST_AND_USAGE</code> values, for example <code>Windows</code> instead of <code>Windows (Amazon VPC)</code>.</p> </li> <li> <p>REGION - The Amazon Web Services Region.</p> </li> <li> <p>SCOPE (Utilization only) - The scope of a Reserved Instance (RI). Values are <code>Region</code> and <code>Availability Zone</code>.</p> </li> <li> <p>SERVICE - The Amazon Web Services service of the reservation, such as Amazon Relational Database Service.</p> </li> <li> <p>TENANCY - The tenancy of the reservation. Values are <code>Shared</code> and <code>Dedicated</code>.</p> </li> </ul> <p>If you set the context to <code>SAVINGS_PLANS</code>, you can use the following dimensions for searching:</p> <ul> <li> <p>SAVINGS_PLANS_TYPE - Type of Savings Plans. Examples are <code>ComputeSavingsPlans</code>, <code>EC2InstanceSavingsPlans</code>, <code>SageMakerSavingsPlans</code>, and <code>DatabaseSavingsPlans</code>.</p> </li> <li> <p>PAYMENT_OPTION - The payment option for the given Savings Plans (for example, All Upfront)</p> </li> <li> <p>REGION - The Amazon Web Services Region.</p> </li> <li> <p>INSTANCE_TYPE_FAMILY - The family of instances (For example, <code>m5</code>)</p> </li> <li> <p>LINKED_ACCOUNT - The Amazon Web Services ID of the member account. The <code>name</code> attribute contains the full name of the member account.</p> </li> <li> <p>SAVINGS_PLAN_ARN - The unique identifier for your Savings Plans.</p> </li> </ul>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>To filter your results, use an <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object.</p> <p>The supported filter shapes depend on <code>Context</code> and on whether you specify <code>SortBy</code>:</p> <ul> <li> <p> <code>COST_AND_USAGE</code> without <code>SortBy</code>: a single <code>Dimensions</code>, <code>Tags</code>, or <code>CostCategories</code> expression, or one <code>And</code> of such expressions. <code>Or</code>, <code>Not</code>, and an <code>And</code> inside another <code>And</code> aren't supported.</p> </li> <li> <p> <code>COST_AND_USAGE</code> with <code>SortBy</code>: <code>And</code>, <code>Or</code>, and <code>Not</code> are supported, nested up to four levels.</p> </li> <li> <p> <code>RESERVATIONS</code> and <code>SAVINGS_PLANS</code>: a single <code>Dimensions</code> expression, a <code>Not</code> expression that contains one <code>Dimensions</code> expression, or one <code>And</code> of such expressions. Each dimension can appear only once. <code>Or</code>, <code>Tags</code>, <code>CostCategories</code>, and an <code>And</code> inside another <code>And</code> aren't supported. For <code>RESERVATIONS</code>, don't specify <code>MatchOptions</code>. For <code>SAVINGS_PLANS</code>, <code>MatchOptions</code> can be only <code>EQUALS</code>, or <code>EQUALS</code> and <code>CASE_SENSITIVE</code>. <code>SortBy</code> isn't supported in these contexts.</p> </li> </ul>
            sort_by (list[capo_cost_explorer.types.sort_definition.SortDefinition], optional): <p>The value that you want to sort the data by.</p> <p>The key represents cost and usage metrics. The following values are supported:</p> <ul> <li> <p> <code>BlendedCost</code> </p> </li> <li> <p> <code>UnblendedCost</code> </p> </li> <li> <p> <code>AmortizedCost</code> </p> </li> <li> <p> <code>NetAmortizedCost</code> </p> </li> <li> <p> <code>NetUnblendedCost</code> </p> </li> <li> <p> <code>UsageQuantity</code> </p> </li> <li> <p> <code>NormalizedUsageAmount</code> </p> </li> <li> <p> <code>BilledCost</code> </p> </li> <li> <p> <code>ContractedCost</code> </p> </li> <li> <p> <code>ListCost</code> </p> </li> <li> <p> <code>PublicEquivalentBilledCost</code> </p> </li> <li> <p> <code>PublicOnDemandCost</code> </p> </li> </ul> <p>The supported values for the <code>SortOrder</code> key are <code>ASCENDING</code> or <code>DESCENDING</code>.</p> <p>When you specify a <code>SortBy</code> paramater, the context must be <code>COST_AND_USAGE</code>. Further, when using <code>SortBy</code>, <code>NextPageToken</code> and <code>SearchString</code> aren't supported.</p>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            max_results (int, optional): <p>The maximum number of objects that are returned for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value for this parameter. This field takes effect only when you specify SortBy in the request. If you don't specify SortBy, Cost Explorer ignores MaxResults.</p> <p>For <code>GetDimensionValues</code>, MaxResults has an upper limit of 1000.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>

        Raises:
            capo_cost_explorer.errors.bill_expiration_exception.BillExpirationException: <p>The requested report expired. Update the date interval and try again.</p>
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.request_changed_exception.RequestChangedException: <p>Your request parameters changed between pages. Try again with the old parameters or without a pagination token.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_dimension_values_request.GetDimensionValuesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_dimension_values_response.GetDimensionValuesResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_dimension_values

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_dimension_values.async_get_dimension_values(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDimensionValues")
        )
        input_: capo_cost_explorer.types.get_dimension_values_request.GetDimensionValuesRequest = {
            "time_period": time_period,
            "dimension": dimension,
        }
        if search_string is not None:
            input_["search_string"] = search_string
        if dimension_key is not None:
            input_["dimension_key"] = dimension_key
        if context is not None:
            input_["context"] = context
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_reservation_coverage(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        granularity: Optional[
            "capo_cost_explorer.types.granularity.Granularity"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        metrics: Optional["capo_cost_explorer.types.metric_names.MetricNames"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
    ) -> "capo_cost_explorer.types.get_reservation_coverage_response.GetReservationCoverageResponse":
        """<p>Retrieves the reservation coverage for your account, which you can use to see how much of your Amazon Elastic Compute Cloud, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, or Amazon OpenSearch Service usage a reservation covers. An organization's management account can see the coverage of the associated member accounts. The filter supports dimensions, tags, and cost categories, combined with one level of <code>And</code> or <code>Not</code>. For any time period, you can filter data about reservation usage by the following dimensions:</p> <ul> <li> <p>AZ</p> </li> <li> <p>CACHE_ENGINE</p> </li> <li> <p>DATABASE_ENGINE</p> </li> <li> <p>DEPLOYMENT_OPTION</p> </li> <li> <p>INSTANCE_TYPE</p> </li> <li> <p>INSTANCE_TYPE_FAMILY</p> </li> <li> <p>LINKED_ACCOUNT</p> </li> <li> <p>PLATFORM</p> </li> <li> <p>REGION</p> </li> <li> <p>SERVICE</p> </li> <li> <p>TAG</p> </li> <li> <p>TENANCY</p> </li> </ul> <p>The dimensions that you can use depend on the service in the <code>SERVICE</code> filter. For details, see <code>Filter</code>.</p> <p>To determine valid values for a dimension, use the <code>GetDimensionValues</code> operation with <code>Context</code> set to <code>COST_AND_USAGE</code>. Coverage filters apply to cost and usage data, so <code>RESERVATIONS</code> values such as <code>Windows</code> or <code>Aurora</code> don't match any coverage data. Use the <code>COST_AND_USAGE</code> spelling, such as <code>Windows (Amazon VPC)</code> or <code>Aurora MySQL</code>.</p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The start and end dates of the period that you want to retrieve data about reservation coverage for. You can retrieve data for a maximum of 13 months: the last 12 months and the current month. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>. </p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group the data by the following attributes. The attributes that you can use depend on the service in the <code>SERVICE</code> filter. If you don't provide a <code>SERVICE</code> filter, Cost Explorer uses Amazon Elastic Compute Cloud - Compute.</p> <ul> <li> <p>Amazon Elastic Compute Cloud - Compute: <code>AZ</code>, <code>INSTANCE_TYPE</code>, <code>INSTANCE_TYPE_FAMILY</code>, <code>LINKED_ACCOUNT</code>, <code>PLATFORM</code>, <code>REGION</code>, and <code>TENANCY</code> </p> </li> <li> <p>Amazon Relational Database Service: <code>AZ</code>, <code>DATABASE_ENGINE</code>, <code>DEPLOYMENT_OPTION</code>, <code>INSTANCE_TYPE</code>, <code>LINKED_ACCOUNT</code>, and <code>REGION</code> </p> </li> <li> <p>Amazon ElastiCache and Amazon MemoryDB: <code>AZ</code>, <code>CACHE_ENGINE</code>, <code>INSTANCE_TYPE</code>, <code>LINKED_ACCOUNT</code>, and <code>REGION</code> </p> </li> <li> <p>Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service: <code>AZ</code>, <code>INSTANCE_TYPE</code>, <code>LINKED_ACCOUNT</code>, and <code>REGION</code> </p> </li> </ul> <p>If you specify two <code>SERVICE</code> values, use only attributes that both services support. You can specify up to four attributes, and only the <code>DIMENSION</code> type is supported.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity, optional): <p>The granularity of the Amazon Web Services cost data for the reservation. Valid values are <code>MONTHLY</code> and <code>DAILY</code>.</p> <p>If <code>GroupBy</code> is set, <code>Granularity</code> can't be set. If <code>Granularity</code> isn't set, the response object doesn't include <code>Granularity</code>, either <code>MONTHLY</code> or <code>DAILY</code>.</p> <p>The <code>GetReservationCoverage</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters coverage data by dimensions. You can filter by the following dimensions:</p> <ul> <li> <p>AZ</p> </li> <li> <p>CACHE_ENGINE</p> </li> <li> <p>DATABASE_ENGINE</p> </li> <li> <p>DEPLOYMENT_OPTION</p> </li> <li> <p>INSTANCE_TYPE</p> </li> <li> <p>INSTANCE_TYPE_FAMILY</p> </li> <li> <p>LINKED_ACCOUNT</p> </li> <li> <p>PLATFORM</p> </li> <li> <p>REGION</p> </li> <li> <p>SERVICE</p> <note> <p>Supported values for <code>SERVICE</code> are Amazon Elastic Compute Cloud - Compute, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service. You can specify up to two <code>SERVICE</code> values.</p> </note> </li> <li> <p>TAG</p> </li> <li> <p>TENANCY</p> </li> </ul> <p>The dimensions that you can use depend on the service in the <code>SERVICE</code> filter. <code>CACHE_ENGINE</code> applies only to Amazon ElastiCache and Amazon MemoryDB. <code>DATABASE_ENGINE</code> and <code>DEPLOYMENT_OPTION</code> apply only to Amazon Relational Database Service. <code>INSTANCE_TYPE_FAMILY</code>, <code>PLATFORM</code>, and <code>TENANCY</code> apply only to Amazon Elastic Compute Cloud - Compute. If you specify two <code>SERVICE</code> values, use only dimensions that both services support.</p> <p> <code>GetReservationCoverage</code> uses the same <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object as the other operations, with the following limits. <code>Filter</code> accepts one <code>Dimensions</code>, <code>Tags</code>, or <code>CostCategories</code> expression, a <code>Not</code> of one of these expressions, or one <code>And</code> of two or more of these. The operation doesn't support <code>Or</code>, an <code>And</code> inside an <code>And</code>, or a <code>Not</code> around any other expression.</p> <p>Each dimension can appear only once in a filter, including inside a <code>Not</code>. <code>Tags</code> is the only exception: you can filter on more than one tag key. You can use only one <code>CostCategories</code> expression. To filter on several values of a dimension, put them in one expression. The operation ORs multiple values for a dimension together.</p> <p>If you don't provide a <code>SERVICE</code> filter, Cost Explorer defaults to EC2.</p>
            metrics (list[str], optional): <p>The measurement that you want your reservation coverage reported in.</p> <p>Valid values are <code>Hour</code>, <code>Unit</code>, and <code>Cost</code>. You can use multiple values in a request. <code>Hour</code> returns <code>CoverageHours</code>, <code>Unit</code> returns <code>CoverageNormalizedUnits</code>, and <code>Cost</code> returns <code>CoverageCost</code>. <code>Unit</code> is supported only for Amazon Elastic Compute Cloud - Compute. If you don't specify <code>Metrics</code>, the response includes only <code>CoverageHours</code>.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>
            sort_by (capo_cost_explorer.types.sort_definition.SortDefinition, optional): <p>The value by which you want to sort the data.</p> <p>The following values are supported for <code>Key</code>:</p> <ul> <li> <p> <code>OnDemandCost</code> </p> </li> <li> <p> <code>CoverageHoursPercentage</code> </p> </li> <li> <p> <code>OnDemandHours</code> </p> </li> <li> <p> <code>ReservedHours</code> </p> </li> <li> <p> <code>TotalRunningHours</code> </p> </li> <li> <p> <code>CoverageNormalizedUnitsPercentage</code> </p> </li> <li> <p> <code>OnDemandNormalizedUnits</code> </p> </li> <li> <p> <code>ReservedNormalizedUnits</code> </p> </li> <li> <p> <code>TotalRunningNormalizedUnits</code> </p> </li> <li> <p> <code>Time</code> </p> </li> </ul> <p>If you specify <code>SortBy</code>, you must also specify <code>SortOrder</code>. There is no default. Supported values for <code>SortOrder</code> are <code>ASCENDING</code> or <code>DESCENDING</code>.</p>
            max_results (int, optional): <p>The maximum number of objects that you returned for this request. If more objects are available, in the response, Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of objects.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_reservation_coverage_request.GetReservationCoverageRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_reservation_coverage_response.GetReservationCoverageResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_reservation_coverage

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_reservation_coverage.async_get_reservation_coverage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetReservationCoverage")
        )
        input_: capo_cost_explorer.types.get_reservation_coverage_request.GetReservationCoverageRequest = {
            "time_period": time_period
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if granularity is not None:
            input_["granularity"] = granularity
        if filter is not None:
            input_["filter"] = filter
        if metrics is not None:
            input_["metrics"] = metrics
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_reservation_purchase_recommendation(
        self,
        *,
        service: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        account_id: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        account_scope: Optional[
            "capo_cost_explorer.types.account_scope.AccountScope"
        ] = None,
        lookback_period_in_days: Optional[
            "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays"
        ] = None,
        term_in_years: Optional[
            "capo_cost_explorer.types.term_in_years.TermInYears"
        ] = None,
        payment_option: Optional[
            "capo_cost_explorer.types.payment_option.PaymentOption"
        ] = None,
        service_specification: Optional[
            "capo_cost_explorer.types.service_specification.ServiceSpecification"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_reservation_purchase_recommendation_response.GetReservationPurchaseRecommendationResponse":
        """<p>Gets recommendations for reservation purchases. These recommendations might help you to reduce your costs. Reservations provide a discounted hourly rate (up to 75%) compared to On-Demand pricing.</p> <p>Amazon Web Services generates your recommendations by identifying your On-Demand usage during a specific time period and collecting your usage into categories that are eligible for a reservation. After Amazon Web Services has these categories, it simulates every combination of reservations in each category of usage to identify the best number of each type of Reserved Instance (RI) to purchase to maximize your estimated savings. </p> <p>For example, Amazon Web Services automatically aggregates your Amazon EC2 Linux, shared tenancy, and c4 family usage in the US West (Oregon) Region and recommends that you buy size-flexible regional reservations to apply to the c4 family usage. Amazon Web Services recommends the smallest size instance in an instance family. This makes it easier to purchase a size-flexible Reserved Instance (RI). Amazon Web Services also shows the equal number of normalized units. This way, you can purchase any instance size that you want. For this example, your RI recommendation is for <code>c4.large</code> because that is the smallest size instance in the c4 instance family.</p>

        Args:
            account_id (str, optional): <p>The account ID that's associated with the recommendation. </p>
            service (str): <p>The specific service that you want recommendations for.</p>
            account_scope (capo_cost_explorer.types.account_scope.AccountScope, optional): <p>The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to <code>PAYER</code>. If the value is <code>LINKED</code>, recommendations are calculated for individual member accounts only.</p>
            lookback_period_in_days (capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays, optional): <p>The number of previous days that you want Amazon Web Services to consider when it calculates your recommendations.</p>
            term_in_years (capo_cost_explorer.types.term_in_years.TermInYears, optional): <p>The reservation term that you want recommendations for.</p>
            payment_option (capo_cost_explorer.types.payment_option.PaymentOption, optional): <p>The reservation purchase option that you want recommendations for.</p>
            service_specification (capo_cost_explorer.types.service_specification.ServiceSpecification, optional): <p>The hardware specifications for the service instances that you want recommendations for, such as standard or convertible Amazon EC2 instances.</p>
            page_size (int, optional): <p>The number of recommendations that you want returned in a single response object.</p>
            next_page_token (str, optional): <p>The pagination token that indicates the next set of results that you want to retrieve.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_reservation_purchase_recommendation_request.GetReservationPurchaseRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_reservation_purchase_recommendation_response.GetReservationPurchaseRecommendationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_reservation_purchase_recommendation

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_reservation_purchase_recommendation.async_get_reservation_purchase_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetReservationPurchaseRecommendation")
        )
        input_: capo_cost_explorer.types.get_reservation_purchase_recommendation_request.GetReservationPurchaseRecommendationRequest = {
            "service": service
        }
        if account_id is not None:
            input_["account_id"] = account_id
        if filter is not None:
            input_["filter"] = filter
        if account_scope is not None:
            input_["account_scope"] = account_scope
        if lookback_period_in_days is not None:
            input_["lookback_period_in_days"] = lookback_period_in_days
        if term_in_years is not None:
            input_["term_in_years"] = term_in_years
        if payment_option is not None:
            input_["payment_option"] = payment_option
        if service_specification is not None:
            input_["service_specification"] = service_specification
        if page_size is not None:
            input_["page_size"] = page_size
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_reservation_purchase_recommendation(
        self,
        *,
        service: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        account_id: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        account_scope: Optional[
            "capo_cost_explorer.types.account_scope.AccountScope"
        ] = None,
        lookback_period_in_days: Optional[
            "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays"
        ] = None,
        term_in_years: Optional[
            "capo_cost_explorer.types.term_in_years.TermInYears"
        ] = None,
        payment_option: Optional[
            "capo_cost_explorer.types.payment_option.PaymentOption"
        ] = None,
        service_specification: Optional[
            "capo_cost_explorer.types.service_specification.ServiceSpecification"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.reservation_purchase_recommendation.ReservationPurchaseRecommendation]":
        _token = next_page_token
        while True:
            _response = await self.get_reservation_purchase_recommendation(
                config_overrides=config_overrides,
                account_id=account_id,
                service=service,
                filter=filter,
                account_scope=account_scope,
                lookback_period_in_days=lookback_period_in_days,
                term_in_years=term_in_years,
                payment_option=payment_option,
                service_specification=service_specification,
                page_size=page_size,
                next_page_token=_token,
            )
            _page = _resolve_path(_response, ("recommendations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_reservation_utilization(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        granularity: Optional[
            "capo_cost_explorer.types.granularity.Granularity"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
    ) -> "capo_cost_explorer.types.get_reservation_utilization_response.GetReservationUtilizationResponse":
        """<p>Retrieves the reservation utilization for your account. Management account in an organization have access to member accounts. You can filter data by dimensions in a time period. You can use <code>GetDimensionValues</code> to determine the possible dimension values. Currently, you can group only by <code>SUBSCRIPTION_ID</code>. </p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>Sets the start and end dates for retrieving Reserved Instance (RI) utilization. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>. </p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>Groups only by <code>SUBSCRIPTION_ID</code>. Metadata is included.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity, optional): <p>If <code>GroupBy</code> is set, <code>Granularity</code> can't be set. If <code>Granularity</code> isn't set, the response object doesn't include <code>Granularity</code>, either <code>MONTHLY</code> or <code>DAILY</code>. If both <code>GroupBy</code> and <code>Granularity</code> aren't set, <code>GetReservationUtilization</code> defaults to <code>DAILY</code>.</p> <p>The <code>GetReservationUtilization</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters utilization data by dimensions. You can filter by the following dimensions:</p> <ul> <li> <p>AZ</p> </li> <li> <p>INSTANCE_TYPE</p> </li> <li> <p>INSTANCE_TYPE_FAMILY</p> </li> <li> <p>LINKED_ACCOUNT</p> </li> <li> <p>PLATFORM</p> </li> <li> <p>REGION</p> </li> <li> <p>SERVICE</p> <note> <p>If not specified, the <code>SERVICE</code> filter defaults to Amazon Elastic Compute Cloud - Compute. Supported values for <code>SERVICE</code> are Amazon Elastic Compute Cloud - Compute, Amazon Relational Database Service, Amazon ElastiCache, Amazon MemoryDB, Amazon Redshift, Amazon Elasticsearch Service, and Amazon OpenSearch Service.</p> </note> </li> <li> <p>SCOPE</p> <p>The valid values for <code>SCOPE</code> are the following. Use them exactly as shown, including capitalization.</p> <ul> <li> <p> <code>Region</code> - Matches reservations that aren't tied to an Availability Zone.</p> </li> <li> <p> <code>Availability Zone</code> - Matches reservations for a specific Availability Zone.</p> </li> </ul> </li> <li> <p>SUBSCRIPTION_ID</p> <note> <p>Values for <code>SUBSCRIPTION_ID</code> must contain only digits.</p> </note> </li> <li> <p>TENANCY</p> </li> </ul> <p> <code>GetReservationUtilization</code> uses the same <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object as the other operations, with the following limits. <code>Filter</code> accepts one <code>Dimensions</code> expression, a <code>Not</code> of one <code>Dimensions</code> expression, or one <code>And</code> of two or more of these. The operation doesn't support <code>Or</code>, an <code>And</code> inside an <code>And</code>, a <code>Not</code> around any other expression, <code>Tags</code>, or <code>CostCategories</code>.</p> <p>Each dimension can appear only once in a filter, including inside a <code>Not</code>. To filter on several values of a dimension, put them in one expression. The operation ORs multiple values for a dimension together.</p>
            sort_by (capo_cost_explorer.types.sort_definition.SortDefinition, optional): <p>The value that you want to sort the data by.</p> <p>The following values are supported for <code>Key</code>:</p> <ul> <li> <p> <code>UtilizationPercentage</code> </p> </li> <li> <p> <code>UtilizationPercentageInUnits</code> </p> </li> <li> <p> <code>PurchasedHours</code> </p> </li> <li> <p> <code>PurchasedUnits</code> </p> </li> <li> <p> <code>TotalActualHours</code> </p> </li> <li> <p> <code>TotalActualUnits</code> </p> </li> <li> <p> <code>UnusedHours</code> </p> </li> <li> <p> <code>UnusedUnits</code> </p> </li> <li> <p> <code>OnDemandCostOfRIHoursUsed</code> </p> </li> <li> <p> <code>NetRISavings</code> </p> </li> <li> <p> <code>TotalPotentialRISavings</code> </p> </li> <li> <p> <code>AmortizedUpfrontFee</code> </p> </li> <li> <p> <code>AmortizedRecurringFee</code> </p> </li> <li> <p> <code>TotalAmortizedFee</code> </p> </li> <li> <p> <code>RICostForUnusedHours</code> </p> </li> <li> <p> <code>RealizedSavings</code> </p> </li> <li> <p> <code>UnrealizedSavings</code> </p> </li> </ul> <p> <code>SortBy</code> applies only when you set <code>GroupBy</code>. If you don't set <code>GroupBy</code>, the operation ignores <code>SortBy</code>, including its <code>Key</code>.</p> <p>If you specify <code>SortBy</code> with <code>GroupBy</code>, you must also specify <code>SortOrder</code>. There is no default. The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>
            max_results (int, optional): <p>The maximum number of objects that you returned for this request. If more objects are available, in the response, Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of objects.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_reservation_utilization_request.GetReservationUtilizationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_reservation_utilization_response.GetReservationUtilizationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_reservation_utilization

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_reservation_utilization.async_get_reservation_utilization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetReservationUtilization")
        )
        input_: capo_cost_explorer.types.get_reservation_utilization_request.GetReservationUtilizationRequest = {
            "time_period": time_period
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if granularity is not None:
            input_["granularity"] = granularity
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_rightsizing_recommendation(
        self,
        *,
        service: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        configuration: Optional[
            "capo_cost_explorer.types.rightsizing_recommendation_configuration.RightsizingRecommendationConfiguration"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_rightsizing_recommendation_response.GetRightsizingRecommendationResponse":
        """<p>Creates recommendations that help you save cost by identifying idle and underutilized Amazon EC2 instances.</p> <p>Recommendations are generated to either downsize or terminate instances, along with providing savings detail and metrics. For more information about calculation and function, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ce-rightsizing.html">Optimizing Your Cost with Rightsizing Recommendations</a> in the <i>Billing and Cost Management User Guide</i>.</p>

        Args:
            configuration (capo_cost_explorer.types.rightsizing_recommendation_configuration.RightsizingRecommendationConfiguration, optional): <p>You can use Configuration to customize recommendations across two attributes. You can choose to view recommendations for instances within the same instance families or across different instance families. You can also choose to view your estimated savings that are associated with recommendations with consideration of existing Savings Plans or RI benefits, or neither. </p>
            service (str): <p>The specific service that you want recommendations for. The only valid value for <code>GetRightsizingRecommendation</code> is "<code>AmazonEC2</code>".</p>
            page_size (int, optional): <p>The number of recommendations that you want returned in a single response object.</p>
            next_page_token (str, optional): <p>The pagination token that indicates the next set of results that you want to retrieve.</p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_rightsizing_recommendation_request.GetRightsizingRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_rightsizing_recommendation_response.GetRightsizingRecommendationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_rightsizing_recommendation

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_rightsizing_recommendation.async_get_rightsizing_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRightsizingRecommendation")
        )
        input_: capo_cost_explorer.types.get_rightsizing_recommendation_request.GetRightsizingRecommendationRequest = {
            "service": service
        }
        if filter is not None:
            input_["filter"] = filter
        if configuration is not None:
            input_["configuration"] = configuration
        if page_size is not None:
            input_["page_size"] = page_size
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_rightsizing_recommendation(
        self,
        *,
        service: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        configuration: Optional[
            "capo_cost_explorer.types.rightsizing_recommendation_configuration.RightsizingRecommendationConfiguration"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.rightsizing_recommendation.RightsizingRecommendation]":
        _token = next_page_token
        while True:
            _response = await self.get_rightsizing_recommendation(
                config_overrides=config_overrides,
                filter=filter,
                configuration=configuration,
                service=service,
                page_size=page_size,
                next_page_token=_token,
            )
            _page = _resolve_path(_response, ("rightsizing_recommendations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_savings_plan_purchase_recommendation_details(
        self,
        *,
        recommendation_detail_id: "capo_cost_explorer.types.recommendation_detail_id.RecommendationDetailId",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_response.GetSavingsPlanPurchaseRecommendationDetailsResponse":
        """<p>Retrieves the details for a Savings Plan recommendation. These details include the hourly data-points that construct the cost, coverage, and utilization charts.</p>

        Args:
            recommendation_detail_id (str): <p>The ID that is associated with the Savings Plan recommendation.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_request.GetSavingsPlanPurchaseRecommendationDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_response.GetSavingsPlanPurchaseRecommendationDetailsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_savings_plan_purchase_recommendation_details

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_savings_plan_purchase_recommendation_details.async_get_savings_plan_purchase_recommendation_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetSavingsPlanPurchaseRecommendationDetails"),
        )
        input_: capo_cost_explorer.types.get_savings_plan_purchase_recommendation_details_request.GetSavingsPlanPurchaseRecommendationDetailsRequest = {
            "recommendation_detail_id": recommendation_detail_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_savings_plans_coverage(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        granularity: Optional[
            "capo_cost_explorer.types.granularity.Granularity"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        metrics: Optional["capo_cost_explorer.types.metric_names.MetricNames"] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
    ) -> "capo_cost_explorer.types.get_savings_plans_coverage_response.GetSavingsPlansCoverageResponse":
        """<p>Retrieves the Savings Plans covered for your account. This enables you to see how much of your cost is covered by a Savings Plan. An organization’s management account can see the coverage of the associated member accounts. The filter supports dimensions and cost categories, combined with one level of <code>And</code> or <code>Not</code>. For details, see <code>Filter</code>. For any time period, you can filter data for Savings Plans usage with the following dimensions:</p> <ul> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>SERVICE</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> </ul> <p>To determine valid values for a dimension, use the <code>GetDimensionValues</code> operation.</p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The time period that you want the usage and costs for. The <code>Start</code> date must be within 13 months. The <code>End</code> date must be after the <code>Start</code> date, and before the current date. Future dates can't be used as an <code>End</code> date.</p>
            group_by (list[capo_cost_explorer.types.group_definition.GroupDefinition], optional): <p>You can group the data using the attributes <code>INSTANCE_TYPE_FAMILY</code>, <code>REGION</code>, or <code>SERVICE</code>.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity, optional): <p>The granularity of the Amazon Web Services cost data for your Savings Plans. <code>Granularity</code> can't be set if <code>GroupBy</code> is set.</p> <p>The <code>GetSavingsPlansCoverage</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters Savings Plans coverage data by dimensions. You can filter data for Savings Plans usage with the following dimensions:</p> <ul> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>SERVICE</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> </ul> <p> <code>GetSavingsPlansCoverage</code> uses the same <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object as the other operations. The filter must have one of the following shapes:</p> <ul> <li> <p>A <code>Dimensions</code> or <code>CostCategories</code> expression.</p> </li> <li> <p>A <code>Not</code> expression that contains one <code>Dimensions</code> or <code>CostCategories</code> expression.</p> </li> <li> <p>An <code>And</code> expression with two or more operands, where each operand has one of the two shapes above.</p> </li> </ul> <p> <code>Or</code> and <code>Tags</code> expressions aren't supported. An <code>And</code> expression can't contain another <code>And</code>, and a <code>Not</code> expression can't contain an <code>And</code> or another <code>Not</code>.</p> <p>Each dimension can appear only once in the filter, including inside <code>Not</code>, and you can use only one <code>CostCategories</code> expression. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR.</p>
            metrics (list[str], optional): <p>The measurement that you want your Savings Plans coverage reported in. The only valid value is <code>SpendCoveredBySavingsPlans</code>.</p>
            next_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>
            max_results (int, optional): <p>The number of items to be returned in a response. The default is <code>20</code>, with a minimum value of <code>1</code>.</p>
            sort_by (capo_cost_explorer.types.sort_definition.SortDefinition, optional): <p>The value that you want to sort the data by.</p> <p>The following values are supported for <code>Key</code>:</p> <ul> <li> <p> <code>SpendCoveredBySavingsPlan</code> </p> </li> <li> <p> <code>OnDemandCost</code> </p> </li> <li> <p> <code>CoveragePercentage</code> </p> </li> <li> <p> <code>TotalCost</code> </p> </li> <li> <p> <code>InstanceFamily</code> </p> </li> <li> <p> <code>Region</code> </p> </li> <li> <p> <code>Service</code> </p> </li> </ul> <p>The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_savings_plans_coverage_request.GetSavingsPlansCoverageRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_savings_plans_coverage_response.GetSavingsPlansCoverageResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_coverage

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_coverage.async_get_savings_plans_coverage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSavingsPlansCoverage")
        )
        input_: capo_cost_explorer.types.get_savings_plans_coverage_request.GetSavingsPlansCoverageRequest = {
            "time_period": time_period
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if granularity is not None:
            input_["granularity"] = granularity
        if filter is not None:
            input_["filter"] = filter
        if metrics is not None:
            input_["metrics"] = metrics
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_by is not None:
            input_["sort_by"] = sort_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_savings_plans_coverage(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        group_by: Optional[
            "capo_cost_explorer.types.group_definitions.GroupDefinitions"
        ] = None,
        granularity: Optional[
            "capo_cost_explorer.types.granularity.Granularity"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        metrics: Optional["capo_cost_explorer.types.metric_names.MetricNames"] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.get_savings_plans_coverage_response.GetSavingsPlansCoverageResponse]":
        _token = next_token
        while True:
            _response = await self.get_savings_plans_coverage(
                config_overrides=config_overrides,
                time_period=time_period,
                group_by=group_by,
                granularity=granularity,
                filter=filter,
                metrics=metrics,
                next_token=_token,
                max_results=max_results,
                sort_by=sort_by,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_savings_plans_purchase_recommendation(
        self,
        *,
        savings_plans_type: "capo_cost_explorer.types.supported_savings_plans_type.SupportedSavingsPlansType",
        term_in_years: "capo_cost_explorer.types.term_in_years.TermInYears",
        payment_option: "capo_cost_explorer.types.payment_option.PaymentOption",
        lookback_period_in_days: "capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        account_scope: Optional[
            "capo_cost_explorer.types.account_scope.AccountScope"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
    ) -> "capo_cost_explorer.types.get_savings_plans_purchase_recommendation_response.GetSavingsPlansPurchaseRecommendationResponse":
        """<p>Retrieves the Savings Plans recommendations for your account. First use <code>StartSavingsPlansPurchaseRecommendationGeneration</code> to generate a new set of recommendations, and then use <code>GetSavingsPlansPurchaseRecommendation</code> to retrieve them.</p>

        Args:
            savings_plans_type (capo_cost_explorer.types.supported_savings_plans_type.SupportedSavingsPlansType): <p>The Savings Plans recommendation type that's requested.</p>
            term_in_years (capo_cost_explorer.types.term_in_years.TermInYears): <p>The savings plan recommendation term that's used to generate these recommendations.</p>
            payment_option (capo_cost_explorer.types.payment_option.PaymentOption): <p>The payment option that's used to generate these recommendations.</p>
            account_scope (capo_cost_explorer.types.account_scope.AccountScope, optional): <p>The account scope that you want your recommendations for. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to <code>PAYER</code>. If the value is <code>LINKED</code>, recommendations are calculated for individual member accounts only.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>
            page_size (int, optional): <p>The number of recommendations that you want returned in a single response object.</p>
            lookback_period_in_days (capo_cost_explorer.types.lookback_period_in_days.LookbackPeriodInDays): <p>The lookback period that's used to generate the recommendation.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>You can filter your recommendations by Account ID with the <code>LINKED_ACCOUNT</code> dimension. To filter your recommendations by Account ID, specify <code>Key</code> as <code>LINKED_ACCOUNT</code> and <code>Value</code> as the comma-separated Acount ID(s) that you want to see Savings Plans purchase recommendations for.</p> <p>For GetSavingsPlansPurchaseRecommendation, the <code>Filter</code> doesn't include <code>CostCategories</code> or <code>Tags</code>. It only includes <code>Dimensions</code>. With <code>Dimensions</code>, <code>Key</code> must be <code>LINKED_ACCOUNT</code> and <code>Value</code> can be a single Account ID or multiple comma-separated Account IDs that you want to see Savings Plans Purchase Recommendations for. <code>AND</code> and <code>OR</code> operators are not supported.</p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_savings_plans_purchase_recommendation_request.GetSavingsPlansPurchaseRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_savings_plans_purchase_recommendation_response.GetSavingsPlansPurchaseRecommendationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_purchase_recommendation

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_purchase_recommendation.async_get_savings_plans_purchase_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSavingsPlansPurchaseRecommendation")
        )
        input_: capo_cost_explorer.types.get_savings_plans_purchase_recommendation_request.GetSavingsPlansPurchaseRecommendationRequest = {
            "savings_plans_type": savings_plans_type,
            "term_in_years": term_in_years,
            "payment_option": payment_option,
            "lookback_period_in_days": lookback_period_in_days,
        }
        if account_scope is not None:
            input_["account_scope"] = account_scope
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if page_size is not None:
            input_["page_size"] = page_size
        if filter is not None:
            input_["filter"] = filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_savings_plans_utilization(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        granularity: Optional[
            "capo_cost_explorer.types.granularity.Granularity"
        ] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
    ) -> "capo_cost_explorer.types.get_savings_plans_utilization_response.GetSavingsPlansUtilizationResponse":
        """<p>Retrieves the Savings Plans utilization for your account across date ranges with daily or monthly granularity. Management account in an organization have access to member accounts. You can use <code>GetDimensionValues</code> in <code>SAVINGS_PLANS</code> to determine the possible dimension values.</p> <note> <p>You can't group by any dimension values for <code>GetSavingsPlansUtilization</code>.</p> </note>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The time period that you want the usage and costs for. The <code>Start</code> date must be within 13 months. The <code>End</code> date must be after the <code>Start</code> date, and before the current date. Future dates can't be used as an <code>End</code> date.</p>
            granularity (capo_cost_explorer.types.granularity.Granularity, optional): <p>The granularity of the Amazon Web Services utilization data for your Savings Plans.</p> <p>The <code>GetSavingsPlansUtilization</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p> <p>With <code>MONTHLY</code>, each result's <code>TimePeriod</code> shows a full calendar month, but its amounts include only the days inside the requested <code>TimePeriod</code>. If <code>TimePeriod</code> doesn't start on the first day of a month, the first result covers only part of that month. The same applies to the last result if <code>TimePeriod</code> doesn't end on the first day of a month. For the current month, the result's <code>End</code> is the first day without complete data.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters Savings Plans utilization coverage data for active Savings Plans dimensions. You can filter data with the following dimensions:</p> <ul> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>SAVINGS_PLAN_ARN</code> </p> </li> <li> <p> <code>SAVINGS_PLANS_TYPE</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>PAYMENT_OPTION</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> </ul> <p> <code>GetSavingsPlansUtilization</code> uses the same <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object as the other operations. The filter must have one of the following shapes:</p> <ul> <li> <p>A <code>Dimensions</code> expression.</p> </li> <li> <p>A <code>Not</code> expression that contains one <code>Dimensions</code> expression.</p> </li> <li> <p>An <code>And</code> expression with two or more operands, where each operand has one of the two shapes above.</p> </li> </ul> <p> <code>Or</code>, <code>Tags</code>, and <code>CostCategories</code> expressions aren't supported. An <code>And</code> expression can't contain another <code>And</code>, and a <code>Not</code> expression can't contain an <code>And</code> or another <code>Not</code>.</p> <p>Each dimension can appear only once in the filter, including inside <code>Not</code>. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR.</p>
            sort_by (capo_cost_explorer.types.sort_definition.SortDefinition, optional): <p>The value that you want to sort the data by.</p> <p>The following values are supported for <code>Key</code>:</p> <ul> <li> <p> <code>UtilizationPercentage</code> </p> </li> <li> <p> <code>TotalCommitment</code> </p> </li> <li> <p> <code>UsedCommitment</code> </p> </li> <li> <p> <code>UnusedCommitment</code> </p> </li> <li> <p> <code>NetSavings</code> </p> </li> </ul> <p>The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_savings_plans_utilization_request.GetSavingsPlansUtilizationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_savings_plans_utilization_response.GetSavingsPlansUtilizationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_utilization

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_utilization.async_get_savings_plans_utilization(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSavingsPlansUtilization")
        )
        input_: capo_cost_explorer.types.get_savings_plans_utilization_request.GetSavingsPlansUtilizationRequest = {
            "time_period": time_period
        }
        if granularity is not None:
            input_["granularity"] = granularity
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_savings_plans_utilization_details(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        data_type: Optional[
            "capo_cost_explorer.types.savings_plans_data_types.SavingsPlansDataTypes"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
    ) -> "capo_cost_explorer.types.get_savings_plans_utilization_details_response.GetSavingsPlansUtilizationDetailsResponse":
        """<p>Retrieves attribute data along with aggregate utilization and savings data for a given time period. This doesn't support granular or grouped data (daily/monthly) in response. You can't retrieve data by dates in a single response similar to <code>GetSavingsPlanUtilization</code>, but you have the option to make multiple calls to <code>GetSavingsPlanUtilizationDetails</code> by providing individual dates. You can use <code>GetDimensionValues</code> in <code>SAVINGS_PLANS</code> to determine the possible dimension values.</p> <note> <p> <code>GetSavingsPlanUtilizationDetails</code> internally groups data by <code>SavingsPlansArn</code>.</p> </note>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The time period that you want the usage and costs for. The <code>Start</code> date must be within 13 months. The <code>End</code> date must be after the <code>Start</code> date.</p> <p>The <code>End</code> date is exclusive. If utilization data isn't complete for the whole period, Cost Explorer moves <code>End</code> earlier to the first day without complete data, unless <code>DataType</code> is only <code>ATTRIBUTES</code>. The response <code>TimePeriod</code> shows the period used.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>Filters Savings Plans utilization coverage data for active Savings Plans dimensions. You can filter data with the following dimensions:</p> <ul> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>SAVINGS_PLAN_ARN</code> </p> </li> <li> <p> <code>SAVINGS_PLANS_TYPE</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>PAYMENT_OPTION</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> </ul> <p> <code>GetSavingsPlansUtilizationDetails</code> uses the same <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object as the other operations. The filter must have one of the following shapes:</p> <ul> <li> <p>A <code>Dimensions</code> expression.</p> </li> <li> <p>A <code>Not</code> expression that contains one <code>Dimensions</code> expression.</p> </li> <li> <p>An <code>And</code> expression with two or more operands, where each operand has one of the two shapes above.</p> </li> </ul> <p> <code>Or</code>, <code>Tags</code>, and <code>CostCategories</code> expressions aren't supported. An <code>And</code> expression can't contain another <code>And</code>, and a <code>Not</code> expression can't contain an <code>And</code> or another <code>Not</code>.</p> <p>Each dimension can appear only once in the filter, including inside <code>Not</code>. To filter on several values of a dimension, put all of the values in one expression. Cost Explorer combines the values in one expression with OR.</p>
            data_type (list[capo_cost_explorer.types.savings_plans_data_type.SavingsPlansDataType], optional): <p>The data type.</p>
            next_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>
            max_results (int, optional): <p>The number of items to be returned in a response. The default is <code>20</code>, with a minimum value of <code>1</code>.</p>
            sort_by (capo_cost_explorer.types.sort_definition.SortDefinition, optional): <p>The value that you want to sort the data by.</p> <p>The following values are supported for <code>Key</code>:</p> <ul> <li> <p> <code>UtilizationPercentage</code> </p> </li> <li> <p> <code>TotalCommitment</code> </p> </li> <li> <p> <code>UsedCommitment</code> </p> </li> <li> <p> <code>UnusedCommitment</code> </p> </li> <li> <p> <code>NetSavings</code> </p> </li> <li> <p> <code>AmortizedRecurringCommitment</code> </p> </li> <li> <p> <code>AmortizedUpfrontCommitment</code> </p> </li> </ul> <p>The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_savings_plans_utilization_details_request.GetSavingsPlansUtilizationDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_savings_plans_utilization_details_response.GetSavingsPlansUtilizationDetailsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_utilization_details

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_savings_plans_utilization_details.async_get_savings_plans_utilization_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSavingsPlansUtilizationDetails")
        )
        input_: capo_cost_explorer.types.get_savings_plans_utilization_details_request.GetSavingsPlansUtilizationDetailsRequest = {
            "time_period": time_period
        }
        if filter is not None:
            input_["filter"] = filter
        if data_type is not None:
            input_["data_type"] = data_type
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_by is not None:
            input_["sort_by"] = sort_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_savings_plans_utilization_details(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        data_type: Optional[
            "capo_cost_explorer.types.savings_plans_data_types.SavingsPlansDataTypes"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definition.SortDefinition"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.get_savings_plans_utilization_details_response.GetSavingsPlansUtilizationDetailsResponse]":
        _token = next_token
        while True:
            _response = await self.get_savings_plans_utilization_details(
                config_overrides=config_overrides,
                time_period=time_period,
                filter=filter,
                data_type=data_type,
                next_token=_token,
                max_results=max_results,
                sort_by=sort_by,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_tags(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        search_string: Optional[
            "capo_cost_explorer.types.search_string.SearchString"
        ] = None,
        tag_key: Optional["capo_cost_explorer.types.tag_key.TagKey"] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        sort_by: Optional[
            "capo_cost_explorer.types.sort_definitions.SortDefinitions"
        ] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        max_results: Optional["capo_cost_explorer.types.max_results.MaxResults"] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.get_tags_response.GetTagsResponse":
        """<p>Queries for available tag keys and tag values for a specified period. You can search the tag values for an arbitrary string. </p>

        Args:
            search_string (str, optional): <p>The value that you want to search for.</p>
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The start and end dates for retrieving the dimension values. The start date is inclusive, but the end date is exclusive. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>.</p>
            tag_key (str, optional): <p>The key of the tag that you want to return values for.</p>
            sort_by (list[capo_cost_explorer.types.sort_definition.SortDefinition], optional): <p>The value that you want to sort the data by.</p> <p>The key represents cost and usage metrics. The following values are supported:</p> <ul> <li> <p> <code>BlendedCost</code> </p> </li> <li> <p> <code>UnblendedCost</code> </p> </li> <li> <p> <code>AmortizedCost</code> </p> </li> <li> <p> <code>NetAmortizedCost</code> </p> </li> <li> <p> <code>NetUnblendedCost</code> </p> </li> <li> <p> <code>UsageQuantity</code> </p> </li> <li> <p> <code>NormalizedUsageAmount</code> </p> </li> <li> <p> <code>BilledCost</code> </p> </li> <li> <p> <code>ContractedCost</code> </p> </li> <li> <p> <code>ListCost</code> </p> </li> <li> <p> <code>PublicEquivalentBilledCost</code> </p> </li> <li> <p> <code>PublicOnDemandCost</code> </p> </li> </ul> <p>The supported values for <code>SortOrder</code> are <code>ASCENDING</code> and <code>DESCENDING</code>.</p> <p>When you use <code>SortBy</code>, <code>NextPageToken</code> and <code>SearchString</code> aren't supported.</p>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            max_results (int, optional): <p>The maximum number of objects that are returned for this request. If MaxResults isn't specified with SortBy, the request returns 1000 results as the default value for this parameter. You can use this field only when you specify SortBy in the request. If you specify a nonzero MaxResults without SortBy, the request fails with a <code>ValidationException</code>.</p> <p>For <code>GetTags</code>, MaxResults has an upper quota of 1000.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size.</p>

        Raises:
            capo_cost_explorer.errors.bill_expiration_exception.BillExpirationException: <p>The requested report expired. Update the date interval and try again.</p>
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.request_changed_exception.RequestChangedException: <p>Your request parameters changed between pages. Try again with the old parameters or without a pagination token.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_tags_request.GetTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_tags_response.GetTagsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_tags

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_tags.async_get_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTags")
        )
        input_: capo_cost_explorer.types.get_tags_request.GetTagsRequest = {
            "time_period": time_period
        }
        if search_string is not None:
            input_["search_string"] = search_string
        if tag_key is not None:
            input_["tag_key"] = tag_key
        if filter is not None:
            input_["filter"] = filter
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_usage_forecast(
        self,
        *,
        time_period: "capo_cost_explorer.types.date_interval.DateInterval",
        metric: "capo_cost_explorer.types.metric.Metric",
        granularity: "capo_cost_explorer.types.granularity.Granularity",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        filter: Optional["capo_cost_explorer.types.expression.Expression"] = None,
        billing_view_arn: Optional[
            "capo_cost_explorer.types.billing_view_arn.BillingViewArn"
        ] = None,
        prediction_interval_level: Optional[
            "capo_cost_explorer.types.prediction_interval_level.PredictionIntervalLevel"
        ] = None,
    ) -> (
        "capo_cost_explorer.types.get_usage_forecast_response.GetUsageForecastResponse"
    ):
        """<p>Retrieves a forecast for how much Amazon Web Services predicts that you will use over the forecast time period that you select, based on your past usage. </p>

        Args:
            time_period (capo_cost_explorer.types.date_interval.DateInterval): <p>The start and end dates of the period that you want to retrieve usage forecast for. The start date is included in the period, but the end date isn't included in the period. For example, if <code>start</code> is <code>2017-01-01</code> and <code>end</code> is <code>2017-05-01</code>, then the cost and usage data is retrieved from <code>2017-01-01</code> up to and including <code>2017-04-30</code> but not including <code>2017-05-01</code>. The start date must be equal to or later than the current date to avoid a validation error.</p>
            metric (capo_cost_explorer.types.metric.Metric): <p>Which metric Cost Explorer uses to create your forecast.</p> <p>Valid values for a <code>GetUsageForecast</code> call are the following:</p> <ul> <li> <p>USAGE_QUANTITY</p> </li> <li> <p>NORMALIZED_USAGE_AMOUNT</p> </li> </ul>
            granularity (capo_cost_explorer.types.granularity.Granularity): <p>How granular you want the forecast to be. You can get 3 months of <code>DAILY</code> forecasts or 18 months of <code>MONTHLY</code> forecasts.</p> <p>The <code>GetUsageForecast</code> operation supports only <code>DAILY</code> and <code>MONTHLY</code> granularities.</p>
            filter (capo_cost_explorer.types.expression.Expression, optional): <p>The filters that you want to use to filter your forecast. The <code>GetUsageForecast</code> API supports filtering by the following dimensions:</p> <ul> <li> <p> <code>AZ</code> </p> </li> <li> <p> <code>INSTANCE_TYPE</code> </p> </li> <li> <p> <code>LINKED_ACCOUNT</code> </p> </li> <li> <p> <code>LINKED_ACCOUNT_NAME</code> </p> </li> <li> <p> <code>OPERATION</code> </p> </li> <li> <p> <code>PURCHASE_TYPE</code> </p> </li> <li> <p> <code>REGION</code> </p> </li> <li> <p> <code>SERVICE</code> </p> </li> <li> <p> <code>USAGE_TYPE</code> </p> </li> <li> <p> <code>USAGE_TYPE_GROUP</code> </p> </li> <li> <p> <code>RECORD_TYPE</code> </p> </li> <li> <p> <code>OPERATING_SYSTEM</code> </p> </li> <li> <p> <code>TENANCY</code> </p> </li> <li> <p> <code>SCOPE</code> </p> </li> <li> <p> <code>PLATFORM</code> </p> </li> <li> <p> <code>SUBSCRIPTION_ID</code> </p> </li> <li> <p> <code>LEGAL_ENTITY_NAME</code> </p> </li> <li> <p> <code>DEPLOYMENT_OPTION</code> </p> </li> <li> <p> <code>DATABASE_ENGINE</code> </p> </li> <li> <p> <code>INSTANCE_TYPE_FAMILY</code> </p> </li> <li> <p> <code>BILLING_ENTITY</code> </p> </li> <li> <p> <code>RESERVATION_ID</code> </p> </li> <li> <p> <code>SAVINGS_PLAN_ARN</code> </p> </li> </ul>
            billing_view_arn (str, optional): <p>The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which particular billing view you want to interact with or retrieve information from when making API calls related to Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the ListBillingViews API.</p>
            prediction_interval_level (int, optional): <p>Amazon Web Services Cost Explorer always returns the mean forecast as a single point. You can request a prediction interval around the mean by specifying a confidence level. The higher the confidence level, the more confident Cost Explorer is about the actual value falling in the prediction interval. Higher confidence levels result in wider prediction intervals.</p>

        Raises:
            capo_cost_explorer.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be <code>HEALTHY</code> to perform this action. Try again when the status is <code>HEALTHY</code>. </p>
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.unresolvable_usage_unit_exception.UnresolvableUsageUnitException: <p>Cost Explorer was unable to identify the usage unit. Provide <code>UsageType/UsageTypeGroup</code> filter selections that contain matching units, for example: <code>hours</code>.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.get_usage_forecast_request.GetUsageForecastRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.get_usage_forecast_response.GetUsageForecastResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.get_usage_forecast

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.get_usage_forecast.async_get_usage_forecast(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetUsageForecast")
        )
        input_: capo_cost_explorer.types.get_usage_forecast_request.GetUsageForecastRequest = {
            "time_period": time_period,
            "metric": metric,
            "granularity": granularity,
        }
        if filter is not None:
            input_["filter"] = filter
        if billing_view_arn is not None:
            input_["billing_view_arn"] = billing_view_arn
        if prediction_interval_level is not None:
            input_["prediction_interval_level"] = prediction_interval_level

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_commitment_purchase_analyses(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        analysis_status: Optional[
            "capo_cost_explorer.types.analysis_status.AnalysisStatus"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.analyses_page_size.AnalysesPageSize"
        ] = None,
        analysis_ids: Optional[
            "capo_cost_explorer.types.analysis_ids.AnalysisIds"
        ] = None,
    ) -> "capo_cost_explorer.types.list_commitment_purchase_analyses_response.ListCommitmentPurchaseAnalysesResponse":
        """<p>Lists the commitment purchase analyses for your account.</p>

        Args:
            analysis_status (capo_cost_explorer.types.analysis_status.AnalysisStatus, optional): <p>The status of the analysis.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results.</p>
            page_size (int, optional): <p>The number of analyses that you want returned in a single response object.</p>
            analysis_ids (list[str], optional): <p>The analysis IDs associated with the commitment purchase analyses.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_commitment_purchase_analyses_request.ListCommitmentPurchaseAnalysesRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_commitment_purchase_analyses_response.ListCommitmentPurchaseAnalysesResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_commitment_purchase_analyses

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_commitment_purchase_analyses.async_list_commitment_purchase_analyses(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCommitmentPurchaseAnalyses")
        )
        input_: capo_cost_explorer.types.list_commitment_purchase_analyses_request.ListCommitmentPurchaseAnalysesRequest = {}
        if analysis_status is not None:
            input_["analysis_status"] = analysis_status
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token
        if page_size is not None:
            input_["page_size"] = page_size
        if analysis_ids is not None:
            input_["analysis_ids"] = analysis_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_commitment_purchase_analyses(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        analysis_status: Optional[
            "capo_cost_explorer.types.analysis_status.AnalysisStatus"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.analyses_page_size.AnalysesPageSize"
        ] = None,
        analysis_ids: Optional[
            "capo_cost_explorer.types.analysis_ids.AnalysisIds"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.analysis_summary.AnalysisSummary]":
        _token = next_page_token
        while True:
            _response = await self.list_commitment_purchase_analyses(
                config_overrides=config_overrides,
                analysis_status=analysis_status,
                next_page_token=_token,
                page_size=page_size,
                analysis_ids=analysis_ids,
            )
            _page = _resolve_path(_response, ("analysis_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cost_allocation_tag_backfill_history(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_allocation_tags_max_results.CostAllocationTagsMaxResults"
        ] = None,
    ) -> "capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_response.ListCostAllocationTagBackfillHistoryResponse":
        """<p> Retrieves a list of your historical cost allocation tag backfill requests, starting with the most recent request. </p>

        Args:
            next_token (str, optional): <p> The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p> The maximum number of objects that are returned for this request. </p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_request.ListCostAllocationTagBackfillHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_response.ListCostAllocationTagBackfillHistoryResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_cost_allocation_tag_backfill_history

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_cost_allocation_tag_backfill_history.async_list_cost_allocation_tag_backfill_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCostAllocationTagBackfillHistory")
        )
        input_: capo_cost_explorer.types.list_cost_allocation_tag_backfill_history_request.ListCostAllocationTagBackfillHistoryRequest = {}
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

    async def iter_list_cost_allocation_tag_backfill_history(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_allocation_tags_max_results.CostAllocationTagsMaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.cost_allocation_tag_backfill_request.CostAllocationTagBackfillRequest]":
        _token = next_token
        while True:
            _response = await self.list_cost_allocation_tag_backfill_history(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("backfill_requests",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cost_allocation_tags(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        status: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_status.CostAllocationTagStatus"
        ] = None,
        tag_keys: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_key_list.CostAllocationTagKeyList"
        ] = None,
        type: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_type.CostAllocationTagType"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_allocation_tags_max_results.CostAllocationTagsMaxResults"
        ] = None,
    ) -> "capo_cost_explorer.types.list_cost_allocation_tags_response.ListCostAllocationTagsResponse":
        """<p>Lists cost allocation tags. All inputs in the API are optional and serve as filters. By default, the operation returns all cost allocation tags.</p>

        Args:
            status (capo_cost_explorer.types.cost_allocation_tag_status.CostAllocationTagStatus, optional): <p>The status of cost allocation tag keys that are returned for this request. </p>
            tag_keys (list[str], optional): <p>The request returns only the cost allocation tag keys in this list. Each key must match exactly, including case and any prefix. List each key only once. Otherwise, the request fails with a <code>ValidationException</code>.</p>
            type (capo_cost_explorer.types.cost_allocation_tag_type.CostAllocationTagType, optional): <p>The request returns only <code>CostAllocationTag</code> objects of this type. The tag type depends on the key:</p> <dl> <dt>AWSGenerated</dt> <dd> <p>The key starts with <code>aws:</code>. Amazon Web Services defines and applies these tags to supported Amazon Web Services resources for cost allocation purposes.</p> </dd> <dt>UserDefined</dt> <dd> <p>The key doesn't start with <code>aws:</code>.</p> </dd> </dl>
            next_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p>The maximum number of objects that are returned for this request. By default, the request returns 100 results. </p>

        Raises:
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_cost_allocation_tags_request.ListCostAllocationTagsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_cost_allocation_tags_response.ListCostAllocationTagsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_cost_allocation_tags

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_cost_allocation_tags.async_list_cost_allocation_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCostAllocationTags")
        )
        input_: capo_cost_explorer.types.list_cost_allocation_tags_request.ListCostAllocationTagsRequest = {}
        if status is not None:
            input_["status"] = status
        if tag_keys is not None:
            input_["tag_keys"] = tag_keys
        if type is not None:
            input_["type"] = type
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

    async def iter_list_cost_allocation_tags(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        status: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_status.CostAllocationTagStatus"
        ] = None,
        tag_keys: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_key_list.CostAllocationTagKeyList"
        ] = None,
        type: Optional[
            "capo_cost_explorer.types.cost_allocation_tag_type.CostAllocationTagType"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_allocation_tags_max_results.CostAllocationTagsMaxResults"
        ] = None,
    ) -> (
        "AsyncIterator[capo_cost_explorer.types.cost_allocation_tag.CostAllocationTag]"
    ):
        _token = next_token
        while True:
            _response = await self.list_cost_allocation_tags(
                config_overrides=config_overrides,
                status=status,
                tag_keys=tag_keys,
                type=type,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("cost_allocation_tags",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cost_category_definitions(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        effective_on: Optional[
            "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_category_max_results.CostCategoryMaxResults"
        ] = None,
        supported_resource_types: Optional[
            "capo_cost_explorer.types.resource_types_filter_input.ResourceTypesFilterInput"
        ] = None,
    ) -> "capo_cost_explorer.types.list_cost_category_definitions_response.ListCostCategoryDefinitionsResponse":
        """<p>Returns the name, Amazon Resource Name (ARN), <code>NumberOfRules</code> and effective dates of all cost categories defined in the account. You have the option to use <code>EffectiveOn</code> and <code>SupportedResourceTypes</code> to return a list of cost categories that were active on a specific date. If there is no <code>EffectiveOn</code> specified, you’ll see cost categories that are effective on the current date. If cost category is still effective, <code>EffectiveEnd</code> is omitted in the response. <code>ListCostCategoryDefinitions</code> supports pagination. The request can have a <code>MaxResults</code> range up to 100.</p>

        Args:
            effective_on (str, optional): <p>The date when the cost category was effective. </p>
            next_token (str, optional): <p>The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p>The number of entries a paginated response contains. The default is 100. To get the next page of results, use <code>NextToken</code>.</p>
            supported_resource_types (list[str], optional): <p> Filter cost category definitions that are supported by given resource types based on the latest version. If the filter is present, the result only includes Cost Categories that supports input resource type. If the filter isn't provided, no filtering is applied. The valid values are <code>billing:rispgroupsharing</code>, <code>billing:billingview</code>, <code>billing:creditsharing</code>, <code>billing:benefitlevelsharing</code>, and <code>billing:benefitgroupsharing</code>. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_cost_category_definitions_request.ListCostCategoryDefinitionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_cost_category_definitions_response.ListCostCategoryDefinitionsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_cost_category_definitions

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_cost_category_definitions.async_list_cost_category_definitions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCostCategoryDefinitions")
        )
        input_: capo_cost_explorer.types.list_cost_category_definitions_request.ListCostCategoryDefinitionsRequest = {}
        if effective_on is not None:
            input_["effective_on"] = effective_on
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if supported_resource_types is not None:
            input_["supported_resource_types"] = supported_resource_types

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_cost_category_definitions(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        effective_on: Optional[
            "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
        ] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_category_max_results.CostCategoryMaxResults"
        ] = None,
        supported_resource_types: Optional[
            "capo_cost_explorer.types.resource_types_filter_input.ResourceTypesFilterInput"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.cost_category_reference.CostCategoryReference]":
        _token = next_token
        while True:
            _response = await self.list_cost_category_definitions(
                config_overrides=config_overrides,
                effective_on=effective_on,
                next_token=_token,
                max_results=max_results,
                supported_resource_types=supported_resource_types,
            )
            _page = _resolve_path(_response, ("cost_category_references",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_cost_category_resource_associations(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        cost_category_arn: Optional["capo_cost_explorer.types.arn.Arn"] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_category_max_results.CostCategoryMaxResults"
        ] = None,
    ) -> "capo_cost_explorer.types.list_cost_category_resource_associations_response.ListCostCategoryResourceAssociationsResponse":
        """<p>Returns resource associations of all cost categories defined in the account. You have the option to use <code>CostCategoryArn</code> to get the association for a specific cost category. For benefit level sharing, the resource ARN is <code>arn:aws:billing::<accountId>:benefitlevelsharing/<ri|sp>/<benefitId>/<prioritized|restricted></code> or <code>arn:aws:billing::<payerAccountId>:benefitlevelsharing/credit/<creditId></code>. For a Reserved Instance, <code><accountId></code> is the management account. For a Savings Plan, it's the account that owns the Savings Plan. For benefit group sharing, the resource ARN is <code>arn:aws:billing::<payerAccountId>:benefitgroupsharing/<risp|credit>/<payerAccountId></code>. <code>ListCostCategoryResourceAssociations</code> supports pagination. The request can have a <code>MaxResults</code> range up to 100. </p>

        Args:
            cost_category_arn (str, optional): <p>The unique identifier for your cost category.</p>
            next_token (str, optional): <p> The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a previous call has more results than the maximum page size. </p>
            max_results (int, optional): <p> The number of entries a paginated response contains. The default is 100. To get the next page of results, use <code>NextToken</code>. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_cost_category_resource_associations_request.ListCostCategoryResourceAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_cost_category_resource_associations_response.ListCostCategoryResourceAssociationsResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_cost_category_resource_associations

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_cost_category_resource_associations.async_list_cost_category_resource_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCostCategoryResourceAssociations")
        )
        input_: capo_cost_explorer.types.list_cost_category_resource_associations_request.ListCostCategoryResourceAssociationsRequest = {}
        if cost_category_arn is not None:
            input_["cost_category_arn"] = cost_category_arn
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

    async def iter_list_cost_category_resource_associations(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        cost_category_arn: Optional["capo_cost_explorer.types.arn.Arn"] = None,
        next_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_cost_explorer.types.cost_category_max_results.CostCategoryMaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.cost_category_resource_association.CostCategoryResourceAssociation]":
        _token = next_token
        while True:
            _response = await self.list_cost_category_resource_associations(
                config_overrides=config_overrides,
                cost_category_arn=cost_category_arn,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("cost_category_resource_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_savings_plans_purchase_recommendation_generation(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        generation_status: Optional[
            "capo_cost_explorer.types.generation_status.GenerationStatus"
        ] = None,
        recommendation_ids: Optional[
            "capo_cost_explorer.types.recommendation_id_list.RecommendationIdList"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_response.ListSavingsPlansPurchaseRecommendationGenerationResponse":
        """<p>Retrieves a list of your historical recommendation generations within the past 30 days.</p>

        Args:
            generation_status (capo_cost_explorer.types.generation_status.GenerationStatus, optional): <p>The status of the recommendation generation.</p>
            recommendation_ids (list[str], optional): <p>The IDs for each specific recommendation.</p>
            page_size (int, optional): <p>The number of recommendations that you want returned in a single response object.</p>
            next_page_token (str, optional): <p>The token to retrieve the next set of results.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid. Try again without a pagination token.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_request.ListSavingsPlansPurchaseRecommendationGenerationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_response.ListSavingsPlansPurchaseRecommendationGenerationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_savings_plans_purchase_recommendation_generation

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_savings_plans_purchase_recommendation_generation.async_list_savings_plans_purchase_recommendation_generation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListSavingsPlansPurchaseRecommendationGeneration"),
        )
        input_: capo_cost_explorer.types.list_savings_plans_purchase_recommendation_generation_request.ListSavingsPlansPurchaseRecommendationGenerationRequest = {}
        if generation_status is not None:
            input_["generation_status"] = generation_status
        if recommendation_ids is not None:
            input_["recommendation_ids"] = recommendation_ids
        if page_size is not None:
            input_["page_size"] = page_size
        if next_page_token is not None:
            input_["next_page_token"] = next_page_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_savings_plans_purchase_recommendation_generation(
        self,
        *,
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        generation_status: Optional[
            "capo_cost_explorer.types.generation_status.GenerationStatus"
        ] = None,
        recommendation_ids: Optional[
            "capo_cost_explorer.types.recommendation_id_list.RecommendationIdList"
        ] = None,
        page_size: Optional[
            "capo_cost_explorer.types.recommendations_page_size.RecommendationsPageSize"
        ] = None,
        next_page_token: Optional[
            "capo_cost_explorer.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_cost_explorer.types.generation_summary.GenerationSummary]":
        _token = next_page_token
        while True:
            _response = (
                await self.list_savings_plans_purchase_recommendation_generation(
                    config_overrides=config_overrides,
                    generation_status=generation_status,
                    recommendation_ids=recommendation_ids,
                    page_size=page_size,
                    next_page_token=_token,
                )
            )
            _page = _resolve_path(_response, ("generation_summary_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_page_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_cost_explorer.types.arn.Arn",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns a list of resource tags associated with the resource specified by the Amazon Resource Name (ARN). </p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html">ResourceTag</a>.</p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_cost_explorer.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def provide_anomaly_feedback(
        self,
        *,
        anomaly_id: "capo_cost_explorer.types.generic_string.GenericString",
        feedback: "capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.provide_anomaly_feedback_response.ProvideAnomalyFeedbackResponse":
        """<p>Modifies the feedback property of a given cost anomaly. </p>

        Args:
            anomaly_id (str): <p>A cost anomaly ID. </p>
            feedback (capo_cost_explorer.types.anomaly_feedback_type.AnomalyFeedbackType): <p>Describes whether the cost anomaly was a planned activity or you considered it an anomaly. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.provide_anomaly_feedback_request.ProvideAnomalyFeedbackRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.provide_anomaly_feedback_response.ProvideAnomalyFeedbackResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.provide_anomaly_feedback

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.provide_anomaly_feedback.async_provide_anomaly_feedback(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ProvideAnomalyFeedback")
        )
        input_: capo_cost_explorer.types.provide_anomaly_feedback_request.ProvideAnomalyFeedbackRequest = {
            "anomaly_id": anomaly_id,
            "feedback": feedback,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_commitment_purchase_analysis(
        self,
        *,
        commitment_purchase_analysis_configuration: "capo_cost_explorer.types.commitment_purchase_analysis_configuration.CommitmentPurchaseAnalysisConfiguration",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.start_commitment_purchase_analysis_response.StartCommitmentPurchaseAnalysisResponse":
        """<p>Specifies the parameters of a planned commitment purchase and starts the generation of the analysis. This enables you to estimate the cost, coverage, and utilization impact of your planned commitment purchases.</p>

        Args:
            commitment_purchase_analysis_configuration (capo_cost_explorer.types.commitment_purchase_analysis_configuration.CommitmentPurchaseAnalysisConfiguration): <p>The configuration for the commitment purchase analysis.</p>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.generation_exists_exception.GenerationExistsException: <p>A request to generate a recommendation or analysis is already in progress.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.start_commitment_purchase_analysis_request.StartCommitmentPurchaseAnalysisRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.start_commitment_purchase_analysis_response.StartCommitmentPurchaseAnalysisResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.start_commitment_purchase_analysis

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.start_commitment_purchase_analysis.async_start_commitment_purchase_analysis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartCommitmentPurchaseAnalysis")
        )
        input_: capo_cost_explorer.types.start_commitment_purchase_analysis_request.StartCommitmentPurchaseAnalysisRequest = {
            "commitment_purchase_analysis_configuration": commitment_purchase_analysis_configuration
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_cost_allocation_tag_backfill(
        self,
        *,
        backfill_from: "capo_cost_explorer.types.zoned_date_time.ZonedDateTime",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.start_cost_allocation_tag_backfill_response.StartCostAllocationTagBackfillResponse":
        """<p> Backfills the activation status (either <code>active</code> or <code>inactive</code>) of all tag keys from <code>BackfillFrom</code> up to the time that you make this request, so that cost data for those months uses each tag key's current status. You can request a backfill once every 24 hours, and only when no other backfill is in progress. Otherwise, the request fails with a <code>BackfillLimitExceededException</code>. </p>

        Args:
            backfill_from (str): <p> The date you want the backfill to start from. The date must be the first day of a month at 00:00:00 UTC, for example <code>2024-02-01T00:00:00Z</code>. You can choose the current month or any of the previous 12 months. You can't choose a future month.</p>

        Raises:
            capo_cost_explorer.errors.backfill_limit_exceeded_exception.BackfillLimitExceededException: <p> The error that's returned when a backfill request is already in progress or was made less than 24 hours ago. Wait until the current request finishes and 24 hours have passed since your last request, then try again. </p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.start_cost_allocation_tag_backfill_request.StartCostAllocationTagBackfillRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.start_cost_allocation_tag_backfill_response.StartCostAllocationTagBackfillResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.start_cost_allocation_tag_backfill

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.start_cost_allocation_tag_backfill.async_start_cost_allocation_tag_backfill(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartCostAllocationTagBackfill")
        )
        input_: capo_cost_explorer.types.start_cost_allocation_tag_backfill_request.StartCostAllocationTagBackfillRequest = {
            "backfill_from": backfill_from
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_savings_plans_purchase_recommendation_generation(
        self, *, config_overrides: Optional[AsyncCostExplorerClientConfig] = None
    ) -> "capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_response.StartSavingsPlansPurchaseRecommendationGenerationResponse":
        """<p>Requests a Savings Plans recommendation generation. This enables you to calculate a fresh set of Savings Plans recommendations that takes your latest usage data and current Savings Plans inventory into account. You can refresh Savings Plans recommendations up to three times daily for a consolidated billing family.</p> <note> <p> <code>StartSavingsPlansPurchaseRecommendationGeneration</code> has no request syntax because no input parameters are needed to support this operation.</p> </note>

        Raises:
            capo_cost_explorer.errors.data_unavailable_exception.DataUnavailableException: <p>The requested data is unavailable.</p>
            capo_cost_explorer.errors.generation_exists_exception.GenerationExistsException: <p>A request to generate a recommendation or analysis is already in progress.</p>
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_request.StartSavingsPlansPurchaseRecommendationGenerationRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_response.StartSavingsPlansPurchaseRecommendationGenerationResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.start_savings_plans_purchase_recommendation_generation

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.start_savings_plans_purchase_recommendation_generation.async_start_savings_plans_purchase_recommendation_generation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartSavingsPlansPurchaseRecommendationGeneration"),
        )
        input_: capo_cost_explorer.types.start_savings_plans_purchase_recommendation_generation_request.StartSavingsPlansPurchaseRecommendationGenerationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        resource_arn: "capo_cost_explorer.types.arn.Arn",
        resource_tags: "capo_cost_explorer.types.resource_tag_list.ResourceTagList",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.tag_resource_response.TagResourceResponse":
        """<p>An API operation for adding one or more tags (key-value pairs) to a resource.</p> <p>You can use the <code>TagResource</code> operation with a resource that already has tags. If you specify a new tag key for the resource, this tag is appended to the list of tags associated with the resource. If you specify a tag key that is already associated with the resource, the new tag value you specify replaces the previous value for that tag.</p> <p>Although the maximum number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html">ResourceTag</a>. </p>
            resource_tags (list[capo_cost_explorer.types.resource_tag.ResourceTag]): <p> A list of tag key-value pairs to be added to the resource.</p> <p>Each tag consists of a key and a value, and each key must be unique for the resource. The following restrictions apply to resource tags:</p> <ul> <li> <p>Although the maximum number of array members is 200, you can assign a maximum of 50 user-tags to one resource. The remaining are reserved for Amazon Web Services use</p> </li> <li> <p>The maximum length of a key is 128 characters</p> </li> <li> <p>The maximum length of a value is 256 characters</p> </li> <li> <p>Keys and values can only contain alphanumeric characters, spaces, and any of the following: <code>_.:/=+@-</code> </p> </li> <li> <p>Keys and values are case sensitive</p> </li> <li> <p>Keys and values are trimmed for any leading or trailing whitespaces</p> </li> <li> <p>Don’t use <code>aws:</code> as a prefix for your keys. This prefix is reserved for Amazon Web Services use</p> </li> </ul>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.too_many_tags_exception.TooManyTagsException: <p>Can occur if you specify a number of tags for a resource greater than the maximum 50 user tags per resource.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.tag_resource

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_cost_explorer.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "resource_tags": resource_tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_cost_explorer.types.arn.Arn",
        resource_tag_keys: "capo_cost_explorer.types.resource_tag_key_list.ResourceTagKeyList",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value. </p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource. For a list of supported resources, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_ResourceTag.html">ResourceTag</a>. </p>
            resource_tag_keys (list[str]): <p>A list of tag keys associated with tags that need to be removed from the resource. If you specify a tag key that doesn't exist, it's ignored. Although the maximum number of array members is 200, user-tag maximum is 50. The remaining are reserved for Amazon Web Services use. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.untag_resource

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_cost_explorer.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "resource_tag_keys": resource_tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_anomaly_monitor(
        self,
        *,
        monitor_arn: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        monitor_name: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
    ) -> "capo_cost_explorer.types.update_anomaly_monitor_response.UpdateAnomalyMonitorResponse":
        """<p>Updates an existing cost anomaly monitor. The changes made are applied going forward, and doesn't change anomalies detected in the past. </p>

        Args:
            monitor_arn (str): <p>Cost anomaly monitor Amazon Resource Names (ARNs). </p>
            monitor_name (str, optional): <p>The new name for the cost anomaly monitor. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_monitor_exception.UnknownMonitorException: <p>The cost anomaly monitor does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.update_anomaly_monitor_request.UpdateAnomalyMonitorRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.update_anomaly_monitor_response.UpdateAnomalyMonitorResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.update_anomaly_monitor

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.update_anomaly_monitor.async_update_anomaly_monitor(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAnomalyMonitor")
        )
        input_: capo_cost_explorer.types.update_anomaly_monitor_request.UpdateAnomalyMonitorRequest = {
            "monitor_arn": monitor_arn
        }
        if monitor_name is not None:
            input_["monitor_name"] = monitor_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_anomaly_subscription(
        self,
        *,
        subscription_arn: "capo_cost_explorer.types.generic_string.GenericString",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        threshold: Optional[
            "capo_cost_explorer.types.nullable_non_negative_double.NullableNonNegativeDouble"
        ] = None,
        frequency: Optional[
            "capo_cost_explorer.types.anomaly_subscription_frequency.AnomalySubscriptionFrequency"
        ] = None,
        monitor_arn_list: Optional[
            "capo_cost_explorer.types.monitor_arn_list.MonitorArnList"
        ] = None,
        subscribers: Optional[
            "capo_cost_explorer.types.subscribers.Subscribers"
        ] = None,
        subscription_name: Optional[
            "capo_cost_explorer.types.generic_string.GenericString"
        ] = None,
        threshold_expression: Optional[
            "capo_cost_explorer.types.expression.Expression"
        ] = None,
    ) -> "capo_cost_explorer.types.update_anomaly_subscription_response.UpdateAnomalySubscriptionResponse":
        """<p>Updates an existing cost anomaly subscription. Specify the fields that you want to update. Omitted fields are unchanged.</p> <note> <p>The JSON below describes the generic construct for each type. See <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_UpdateAnomalySubscription.html#API_UpdateAnomalySubscription_RequestParameters">Request Parameters</a> for possible values as they apply to <code>AnomalySubscription</code>.</p> </note>

        Args:
            subscription_arn (str): <p>A cost anomaly subscription Amazon Resource Name (ARN). </p>
            threshold (float, optional): <p>(deprecated)</p> <p>The update to the threshold value for receiving notifications. </p> <p>This field has been deprecated. To update a threshold, use ThresholdExpression. Continued use of Threshold will be treated as shorthand syntax for a ThresholdExpression.</p> <p>You can specify either Threshold or ThresholdExpression, but not both.</p>
            frequency (capo_cost_explorer.types.anomaly_subscription_frequency.AnomalySubscriptionFrequency, optional): <p>The update to the frequency value that subscribers receive notifications. </p>
            monitor_arn_list (list[str], optional): <p>A list of cost anomaly monitor ARNs. </p>
            subscribers (list[capo_cost_explorer.types.subscriber.Subscriber], optional): <p>The update to the subscriber list. </p>
            subscription_name (str, optional): <p>The new name of the subscription. </p>
            threshold_expression (capo_cost_explorer.types.expression.Expression, optional): <p>The update to the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Expression.html">Expression</a> object used to specify the anomalies that you want to generate alerts for. This supports dimensions and nested expressions. The supported dimensions are <code>ANOMALY_TOTAL_IMPACT_ABSOLUTE</code> and <code>ANOMALY_TOTAL_IMPACT_PERCENTAGE</code>, corresponding to an anomaly’s TotalImpact and TotalImpactPercentage, respectively (see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_Impact.html">Impact</a> for more details). The supported nested expression types are <code>AND</code> and <code>OR</code>. The match option <code>GREATER_THAN_OR_EQUAL</code> is required. Values must be numbers between 0 and 10,000,000,000 in string format.</p> <p>You can specify either Threshold or ThresholdExpression, but not both.</p> <p>The following are examples of valid ThresholdExpressions:</p> <ul> <li> <p>Absolute threshold: <code>{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }</code> </p> </li> <li> <p>Percentage threshold: <code>{ "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }</code> </p> </li> <li> <p> <code>AND</code> two thresholds together: <code>{ "And": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }</code> </p> </li> <li> <p> <code>OR</code> two thresholds together: <code>{ "Or": [ { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_ABSOLUTE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } }, { "Dimensions": { "Key": "ANOMALY_TOTAL_IMPACT_PERCENTAGE", "MatchOptions": [ "GREATER_THAN_OR_EQUAL" ], "Values": [ "100" ] } } ] }</code> </p> </li> </ul>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.unknown_monitor_exception.UnknownMonitorException: <p>The cost anomaly monitor does not exist for the account. </p>
            capo_cost_explorer.errors.unknown_subscription_exception.UnknownSubscriptionException: <p>The cost anomaly subscription does not exist for the account. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.update_anomaly_subscription_request.UpdateAnomalySubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.update_anomaly_subscription_response.UpdateAnomalySubscriptionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.update_anomaly_subscription

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.update_anomaly_subscription.async_update_anomaly_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAnomalySubscription")
        )
        input_: capo_cost_explorer.types.update_anomaly_subscription_request.UpdateAnomalySubscriptionRequest = {
            "subscription_arn": subscription_arn
        }
        if threshold is not None:
            input_["threshold"] = threshold
        if frequency is not None:
            input_["frequency"] = frequency
        if monitor_arn_list is not None:
            input_["monitor_arn_list"] = monitor_arn_list
        if subscribers is not None:
            input_["subscribers"] = subscribers
        if subscription_name is not None:
            input_["subscription_name"] = subscription_name
        if threshold_expression is not None:
            input_["threshold_expression"] = threshold_expression

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_cost_allocation_tags_status(
        self,
        *,
        cost_allocation_tags_status: "capo_cost_explorer.types.cost_allocation_tag_status_list.CostAllocationTagStatusList",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
    ) -> "capo_cost_explorer.types.update_cost_allocation_tags_status_response.UpdateCostAllocationTagsStatusResponse":
        """<p>Updates status for cost allocation tags in bulk, with maximum batch size of 20. If the tag status that's updated is the same as the existing tag status, the request doesn't fail. Instead, it doesn't change the tag status (for example, activating the active tag). If some tag keys in the request don't exist, the operation updates the other tag keys and returns an entry in <code>Errors</code> for each missing key.</p> <p>If none of the tag keys exist, the request fails with a <code>ValidationException</code>. Check that the tag keys exist, then try again. If the update would take your account over its quota of active cost allocation tag keys, the request fails with a <code>ValidationException</code>. In that case, the request doesn't change the status of any tag key. You can't include the same tag key more than once in a request.</p>

        Args:
            cost_allocation_tags_status (list[capo_cost_explorer.types.cost_allocation_tag_status_entry.CostAllocationTagStatusEntry]): <p>The list of <code>CostAllocationTagStatusEntry</code> objects that are used to update cost allocation tags status for this request. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.update_cost_allocation_tags_status_request.UpdateCostAllocationTagsStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.update_cost_allocation_tags_status_response.UpdateCostAllocationTagsStatusResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.update_cost_allocation_tags_status

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.update_cost_allocation_tags_status.async_update_cost_allocation_tags_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCostAllocationTagsStatus")
        )
        input_: capo_cost_explorer.types.update_cost_allocation_tags_status_request.UpdateCostAllocationTagsStatusRequest = {
            "cost_allocation_tags_status": cost_allocation_tags_status
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_cost_category_definition(
        self,
        *,
        cost_category_arn: "capo_cost_explorer.types.arn.Arn",
        rule_version: "capo_cost_explorer.types.cost_category_rule_version.CostCategoryRuleVersion",
        rules: "capo_cost_explorer.types.cost_category_rules_list.CostCategoryRulesList",
        config_overrides: Optional[AsyncCostExplorerClientConfig] = None,
        effective_start: Optional[
            "capo_cost_explorer.types.zoned_date_time.ZonedDateTime"
        ] = None,
        default_value: Optional[
            "capo_cost_explorer.types.cost_category_value.CostCategoryValue"
        ] = None,
        split_charge_rules: Optional[
            "capo_cost_explorer.types.cost_category_split_charge_rules_list.CostCategorySplitChargeRulesList"
        ] = None,
    ) -> "capo_cost_explorer.types.update_cost_category_definition_response.UpdateCostCategoryDefinitionResponse":
        """<p>Updates an existing cost category. Changes apply from <code>EffectiveStart</code>, or from the first day of the current month if you don't specify it. To apply changes to earlier months, set <code>EffectiveStart</code> to the first day of a month in the previous 12 months.</p>

        Args:
            cost_category_arn (str): <p>The unique identifier for your cost category.</p>
            effective_start (str, optional): <p>The cost category's effective start date. It can only be a billing start date (first day of the month). If the date isn't provided, it's the first day of the current month. Dates can't be before the previous twelve months, or in the future.</p>
            rules (list[capo_cost_explorer.types.cost_category_rule.CostCategoryRule]): <p>The <code>Expression</code> object used to categorize costs. For more information, see <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_CostCategoryRule.html">CostCategoryRule </a>. </p>
            split_charge_rules (list[capo_cost_explorer.types.cost_category_split_charge_rule.CostCategorySplitChargeRule], optional): <p> The split charge rules used to allocate your charges between your cost category values. </p>

        Raises:
            capo_cost_explorer.errors.limit_exceeded_exception.LimitExceededException: <p>You made too many calls in a short period of time. Try again later.</p>
            capo_cost_explorer.errors.resource_not_found_exception.ResourceNotFoundException: <p> The specified ARN in the request doesn't exist. </p>
            capo_cost_explorer.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> You've reached the limit on the number of resources you can create, or exceeded the size of an individual resource. </p>
            capo_cost_explorer.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cost_explorer.types.update_cost_category_definition_request.UpdateCostCategoryDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_cost_explorer.types.update_cost_category_definition_response.UpdateCostCategoryDefinitionResponse"
        ]:
            import capo_cost_explorer._operations.aws_insights_index_service.update_cost_category_definition

            (
                output,
                http_response,
            ) = await capo_cost_explorer._operations.aws_insights_index_service.update_cost_category_definition.async_update_cost_category_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCostCategoryDefinition")
        )
        input_: capo_cost_explorer.types.update_cost_category_definition_request.UpdateCostCategoryDefinitionRequest = {
            "cost_category_arn": cost_category_arn,
            "rule_version": rule_version,
            "rules": rules,
        }
        if effective_start is not None:
            input_["effective_start"] = effective_start
        if default_value is not None:
            input_["default_value"] = default_value
        if split_charge_rules is not None:
            input_["split_charge_rules"] = split_charge_rules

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
