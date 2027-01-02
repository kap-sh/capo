"""Generated from Smithy shape ``com.amazonaws.appmonetization#AWSMonetizationAIFrontEnd``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_appmonetization._auth._signers
import capo_appmonetization._auth._sigv4
from capo_appmonetization._auth._identity import Credentials
from capo_appmonetization._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_appmonetization._auth._zapros_handler import AuthMiddleware
from capo_appmonetization._pagination import resolve_path as _resolve_path
from capo_appmonetization._resources.aws_monetization_ai_front_end.app_resource import (
    AsyncAppResource,
)
from capo_appmonetization._services._aws_config import aaws_config
from capo_appmonetization._services._pipeline import (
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
    import capo_appmonetization.types.alternative_inputs
    import capo_appmonetization.types.app
    import capo_appmonetization.types.app_description
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.app_name
    import capo_appmonetization.types.archive_metric_request
    import capo_appmonetization.types.archive_metric_response
    import capo_appmonetization.types.archive_plan_request
    import capo_appmonetization.types.archive_plan_response
    import capo_appmonetization.types.billable_action_list
    import capo_appmonetization.types.billing_period
    import capo_appmonetization.types.business_type
    import capo_appmonetization.types.cancel_subscription_request
    import capo_appmonetization.types.cancel_subscription_response
    import capo_appmonetization.types.checkout_item_list
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.cost_inputs
    import capo_appmonetization.types.cost_tracking_configuration
    import capo_appmonetization.types.cost_type
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.create_app_payment_registration_request
    import capo_appmonetization.types.create_app_payment_registration_response
    import capo_appmonetization.types.create_app_request
    import capo_appmonetization.types.create_app_response
    import capo_appmonetization.types.create_billing_portal_session_request
    import capo_appmonetization.types.create_billing_portal_session_response
    import capo_appmonetization.types.create_metric_request
    import capo_appmonetization.types.create_metric_response
    import capo_appmonetization.types.create_one_time_checkout_session_request
    import capo_appmonetization.types.create_one_time_checkout_session_response
    import capo_appmonetization.types.create_one_time_price_request
    import capo_appmonetization.types.create_one_time_price_response
    import capo_appmonetization.types.create_plan_request
    import capo_appmonetization.types.create_plan_response
    import capo_appmonetization.types.create_subscription_checkout_session_request
    import capo_appmonetization.types.create_subscription_checkout_session_response
    import capo_appmonetization.types.currency
    import capo_appmonetization.types.custom_charge_list
    import capo_appmonetization.types.customer_segment
    import capo_appmonetization.types.delete_app_request
    import capo_appmonetization.types.delete_app_response
    import capo_appmonetization.types.delete_one_time_price_request
    import capo_appmonetization.types.delete_one_time_price_response
    import capo_appmonetization.types.delete_third_party_cost_request
    import capo_appmonetization.types.delete_third_party_cost_response
    import capo_appmonetization.types.developer_address
    import capo_appmonetization.types.email
    import capo_appmonetization.types.event_properties
    import capo_appmonetization.types.feature_scores
    import capo_appmonetization.types.get_app_infra_cost_summary_request
    import capo_appmonetization.types.get_app_infra_cost_summary_response
    import capo_appmonetization.types.get_app_payment_registration_request
    import capo_appmonetization.types.get_app_payment_registration_response
    import capo_appmonetization.types.get_app_request
    import capo_appmonetization.types.get_app_response
    import capo_appmonetization.types.get_app_revenue_summary_request
    import capo_appmonetization.types.get_app_revenue_summary_response
    import capo_appmonetization.types.get_app_subscription_summary_request
    import capo_appmonetization.types.get_app_subscription_summary_response
    import capo_appmonetization.types.get_app_usage_summary_request
    import capo_appmonetization.types.get_app_usage_summary_response
    import capo_appmonetization.types.get_entitlement_decision_request
    import capo_appmonetization.types.get_entitlement_decision_response
    import capo_appmonetization.types.get_metric_request
    import capo_appmonetization.types.get_metric_response
    import capo_appmonetization.types.get_metric_usage_max_results
    import capo_appmonetization.types.get_metric_usage_request
    import capo_appmonetization.types.get_metric_usage_response
    import capo_appmonetization.types.get_one_time_price_request
    import capo_appmonetization.types.get_one_time_price_response
    import capo_appmonetization.types.get_plan_recommendation_request
    import capo_appmonetization.types.get_plan_recommendation_response
    import capo_appmonetization.types.get_plan_request
    import capo_appmonetization.types.get_plan_response
    import capo_appmonetization.types.get_subscription_history_request
    import capo_appmonetization.types.get_subscription_history_response
    import capo_appmonetization.types.get_subscription_request
    import capo_appmonetization.types.get_subscription_response
    import capo_appmonetization.types.get_third_party_cost_request
    import capo_appmonetization.types.get_third_party_cost_response
    import capo_appmonetization.types.hourly_rate
    import capo_appmonetization.types.infra_cost_summary_dimension
    import capo_appmonetization.types.infra_cost_summary_filter_by
    import capo_appmonetization.types.invoice_logo
    import capo_appmonetization.types.legal_name
    import capo_appmonetization.types.list_apps_request
    import capo_appmonetization.types.list_apps_response
    import capo_appmonetization.types.list_metrics_request
    import capo_appmonetization.types.list_metrics_response
    import capo_appmonetization.types.list_one_time_prices_request
    import capo_appmonetization.types.list_one_time_prices_response
    import capo_appmonetization.types.list_plans_request
    import capo_appmonetization.types.list_plans_response
    import capo_appmonetization.types.list_subscriptions_request
    import capo_appmonetization.types.list_subscriptions_response
    import capo_appmonetization.types.list_tags_for_resource_request
    import capo_appmonetization.types.list_tags_for_resource_response
    import capo_appmonetization.types.list_third_party_costs_request
    import capo_appmonetization.types.list_third_party_costs_response
    import capo_appmonetization.types.market_inputs
    import capo_appmonetization.types.max_results
    import capo_appmonetization.types.metric
    import capo_appmonetization.types.metric_definition
    import capo_appmonetization.types.metric_description
    import capo_appmonetization.types.metric_display_name
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.metric_usage
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.one_time_price
    import capo_appmonetization.types.one_time_price_definition
    import capo_appmonetization.types.one_time_price_id
    import capo_appmonetization.types.operation_name
    import capo_appmonetization.types.payment_registration_id
    import capo_appmonetization.types.plan
    import capo_appmonetization.types.plan_definition
    import capo_appmonetization.types.plan_id
    import capo_appmonetization.types.plan_options
    import capo_appmonetization.types.plan_recommendation_app_name
    import capo_appmonetization.types.plan_recommendation_app_type
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.publish_draft_request
    import capo_appmonetization.types.publish_draft_response
    import capo_appmonetization.types.put_aws_service_event_request
    import capo_appmonetization.types.put_aws_service_event_response
    import capo_appmonetization.types.put_custom_charges_request
    import capo_appmonetization.types.put_custom_charges_response
    import capo_appmonetization.types.put_event_request
    import capo_appmonetization.types.put_event_response
    import capo_appmonetization.types.put_third_party_cost_request
    import capo_appmonetization.types.put_third_party_cost_response
    import capo_appmonetization.types.quantity
    import capo_appmonetization.types.region
    import capo_appmonetization.types.request_context
    import capo_appmonetization.types.request_scope
    import capo_appmonetization.types.resource_arn
    import capo_appmonetization.types.revenue_summary_dimension
    import capo_appmonetization.types.revenue_summary_filter_by
    import capo_appmonetization.types.seller_display_name
    import capo_appmonetization.types.service_name
    import capo_appmonetization.types.session_duration_seconds
    import capo_appmonetization.types.source_event_type
    import capo_appmonetization.types.subscription
    import capo_appmonetization.types.subscription_summary
    import capo_appmonetization.types.subscription_summary_dimension
    import capo_appmonetization.types.subscription_summary_filter_by
    import capo_appmonetization.types.support_phone
    import capo_appmonetization.types.tag_key_list
    import capo_appmonetization.types.tag_map
    import capo_appmonetization.types.tag_resource_request
    import capo_appmonetization.types.tag_resource_response
    import capo_appmonetization.types.taggable_resource_arn
    import capo_appmonetization.types.tax_registration_list
    import capo_appmonetization.types.tax_registration_number
    import capo_appmonetization.types.third_party_cost_description
    import capo_appmonetization.types.third_party_cost_frequency
    import capo_appmonetization.types.third_party_cost_id
    import capo_appmonetization.types.third_party_cost_item
    import capo_appmonetization.types.third_party_cost_label
    import capo_appmonetization.types.third_party_cost_month
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.unit_name
    import capo_appmonetization.types.untag_resource_request
    import capo_appmonetization.types.untag_resource_response
    import capo_appmonetization.types.update_app_payment_registration_request
    import capo_appmonetization.types.update_app_payment_registration_response
    import capo_appmonetization.types.update_app_request
    import capo_appmonetization.types.update_app_response
    import capo_appmonetization.types.update_metric_request
    import capo_appmonetization.types.update_metric_response
    import capo_appmonetization.types.update_one_time_price_request
    import capo_appmonetization.types.update_one_time_price_response
    import capo_appmonetization.types.update_plan_request
    import capo_appmonetization.types.update_plan_response
    import capo_appmonetization.types.url
    import capo_appmonetization.types.usage_summary_dimension
    import capo_appmonetization.types.usage_summary_filter_by
    import capo_appmonetization.types.user_id
    import capo_appmonetization.types.value_kind
    import capo_appmonetization.types.value_share


class AsyncAppMonetizationClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAppMonetizationClient:
    """A client for the ``AppMonetization`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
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
        self._config = AsyncAppMonetizationClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.app_resource = AsyncAppResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAppMonetizationClientConfig = config_overrides or {}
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
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def archive_metric(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        metric_id: "capo_appmonetization.types.metric_id.MetricId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.archive_metric_response.ArchiveMetricResponse":
        """Archives a metric, removing its definition from the app's draft configuration. The removal takes effect on the next call to PublishDraft. Already-recorded usage events and usage history are retained; archiving only stops the metric from aggregating further usage. Any plan quota or usage pack keyed to the metric is removed with it. If the metric was published, its metric ID and display name are permanently retired and cannot be reused.

        Args:
            app_id (str): The ID of the app.
            metric_id (str): The ID of the metric to archive.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.archive_metric_request.ArchiveMetricRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.archive_metric_response.ArchiveMetricResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.archive_metric

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.archive_metric.async_archive_metric(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ArchiveMetric")
        )
        input_: capo_appmonetization.types.archive_metric_request.ArchiveMetricRequest = {
            "app_id": app_id,
            "metric_id": metric_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def archive_plan(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        plan_id: "capo_appmonetization.types.plan_id.PlanId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.archive_plan_response.ArchivePlanResponse":
        """Archives a plan, removing it from the app's draft configuration so that it can no longer be subscribed to. The removal takes effect on the next call to PublishDraft. Existing subscriptions to the plan are unaffected, and the plan's display name is freed for reuse. The plan's included quotas are removed with it.

        Args:
            app_id (str): The ID of the app.
            plan_id (str): The identifier of the plan. We generate this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.archive_plan_request.ArchivePlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.archive_plan_response.ArchivePlanResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.archive_plan

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.archive_plan.async_archive_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ArchivePlan")
        )
        input_: capo_appmonetization.types.archive_plan_request.ArchivePlanRequest = {
            "app_id": app_id,
            "plan_id": plan_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_subscription(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        effective_at: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.cancel_subscription_response.CancelSubscriptionResponse":
        """Cancels a user's subscription at the end of the current billing period.

        Args:
            app_id (str): The ID of the app.
            user_id (str): An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
            effective_at (datetime.datetime): The subscription's current effective time, as returned by GetSubscription, used as an optimistic-concurrency check. If GetSubscription returns a pending change, pass `pendingChange.effectiveAt`; otherwise pass `subscription.effectiveAt`. This value does not choose when the cancellation takes effect: a new cancellation takes effect at the end of the current billing period, returned as `cancellationEffectiveAt`. If the subscription's effective time has changed since you read it (for example, because another plan change was made), the value no longer matches and the request fails with ConflictException; call GetSubscription again and retry with the new value. If the subscription is already cancelled or a cancellation is already scheduled, the request returns its current state and does not compare this value.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.cancel_subscription_request.CancelSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.cancel_subscription_response.CancelSubscriptionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.cancel_subscription

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.cancel_subscription.async_cancel_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelSubscription")
        )
        input_: capo_appmonetization.types.cancel_subscription_request.CancelSubscriptionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "effective_at": effective_at,
            "scope": scope,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app(
        self,
        *,
        name: "capo_appmonetization.types.app_name.AppName",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        description: Optional[
            "capo_appmonetization.types.app_description.AppDescription"
        ] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_appmonetization.types.tag_map.TagMap"] = None,
        cost_tracking: Optional[
            "capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration"
        ] = None,
    ) -> "capo_appmonetization.types.create_app_response.CreateAppResponse":
        """Creates an app. AWS App Monetization assigns a unique app identifier. This operation is idempotent: a repeated request with the same clientToken returns the app created by the original request.

        Args:
            name (str): A human-readable display name for the app.
            description (str, optional): A longer description of what the app does.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.
            tags (dict[str, str], optional): Optional tags to add to the app when it is created. To add tags when you create the app, you must also have permission for appmonetization:TagResource.
            cost_tracking (capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration, optional): Optional cost-tracking configuration: the IAM role AWS App Monetization uses to track this app's AWS costs. To pass a role, you must have permission for iam:PassRole on it.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.idempotency_conflict_exception.IdempotencyConflictException: The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_app_request.CreateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_app_response.CreateAppResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_app

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_app.async_create_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApp")
        )
        input_: capo_appmonetization.types.create_app_request.CreateAppRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags
        if cost_tracking is not None:
            input_["cost_tracking"] = cost_tracking

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app_payment_registration(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        return_url: "capo_appmonetization.types.url.Url",
        refresh_url: "capo_appmonetization.types.url.Url",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        legal_name: Optional["capo_appmonetization.types.legal_name.LegalName"] = None,
        developer_address: Optional[
            "capo_appmonetization.types.developer_address.DeveloperAddress"
        ] = None,
        tax_registration_number: Optional[
            "capo_appmonetization.types.tax_registration_number.TaxRegistrationNumber"
        ] = None,
        business_type: Optional[
            "capo_appmonetization.types.business_type.BusinessType"
        ] = None,
        email: Optional["capo_appmonetization.types.email.Email"] = None,
        support_email: Optional["capo_appmonetization.types.email.Email"] = None,
        display_name: Optional[
            "capo_appmonetization.types.seller_display_name.SellerDisplayName"
        ] = None,
        support_phone: Optional[
            "capo_appmonetization.types.support_phone.SupportPhone"
        ] = None,
        invoice_logo: Optional[
            "capo_appmonetization.types.invoice_logo.InvoiceLogo"
        ] = None,
        tax_registrations: Optional[
            "capo_appmonetization.types.tax_registration_list.TaxRegistrationList"
        ] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.create_app_payment_registration_response.CreateAppPaymentRegistrationResponse":
        """Creates a hosted URL that an app owner uses to register payment and tax details.

        Args:
            app_id (str): The ID of the app being registered for payment.
            legal_name (str, optional): Your registered legal name.
            developer_address (capo_appmonetization.types.developer_address.DeveloperAddress, optional): Your business address.
            tax_registration_number (str, optional): Your tax registration number (for example, VAT, GST, or EIN).
            business_type (capo_appmonetization.types.business_type.BusinessType, optional): Whether the seller is an individual or a registered business.
            email (str, optional): Your primary contact email for this registration, distinct from supportEmail (the address shown to customers). If you omit it, AWS App Monetization uses supportEmail.
            support_email (str, optional): Your support email address, displayed in the invoice footer.
            display_name (str, optional): Customer-facing name (doing-business-as) shown to buyers on invoices, distinct from legalName.
            support_phone (str, optional): Customer-facing support phone number shown to buyers on invoices.
            invoice_logo (bytes, optional): Logo printed on the seller's invoices: raw PNG or JPEG bytes, up to 100 KiB. The image type is detected from the bytes. Write-only: the logo is not returned by GetAppPaymentRegistration.
            tax_registrations (list[capo_appmonetization.types.tax_registration.TaxRegistration], optional): The jurisdictions where the seller is registered to collect tax.
            return_url (str): The URL the seller's browser is redirected to after completing hosted registration.
            refresh_url (str): The URL the seller's browser is redirected to if the hosted registration session expires.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_app_payment_registration_request.CreateAppPaymentRegistrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_app_payment_registration_response.CreateAppPaymentRegistrationResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_app_payment_registration

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_app_payment_registration.async_create_app_payment_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appmonetization.types.create_app_payment_registration_request.CreateAppPaymentRegistrationRequest",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.create_app_payment_registration_request

            return capo_appmonetization.types.create_app_payment_registration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAppPaymentRegistration", redact_input=_redact_input
            ),
        )
        input_: capo_appmonetization.types.create_app_payment_registration_request.CreateAppPaymentRegistrationRequest = {
            "app_id": app_id,
            "return_url": return_url,
            "refresh_url": refresh_url,
            "scope": scope,
        }
        if legal_name is not None:
            input_["legal_name"] = legal_name
        if developer_address is not None:
            input_["developer_address"] = developer_address
        if tax_registration_number is not None:
            input_["tax_registration_number"] = tax_registration_number
        if business_type is not None:
            input_["business_type"] = business_type
        if email is not None:
            input_["email"] = email
        if support_email is not None:
            input_["support_email"] = support_email
        if display_name is not None:
            input_["display_name"] = display_name
        if support_phone is not None:
            input_["support_phone"] = support_phone
        if invoice_logo is not None:
            input_["invoice_logo"] = invoice_logo
        if tax_registrations is not None:
            input_["tax_registrations"] = tax_registrations
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_billing_portal_session(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        return_url: "capo_appmonetization.types.url.Url",
        refresh_url: "capo_appmonetization.types.url.Url",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        session_duration_seconds: Optional[
            "capo_appmonetization.types.session_duration_seconds.SessionDurationSeconds"
        ] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.create_billing_portal_session_response.CreateBillingPortalSessionResponse":
        """Opens the AWS App Monetization hosted customer billing portal for a user. This operation returns the billing portal URL that your application redirects the user's browser to. No state is persisted.

        Args:
            app_id (str): The ID of the app the portal is for.
            user_id (str): The ID of the end user the portal is for. Do not include personally identifiable or otherwise sensitive data in this value.
            return_url (str): A URL in your app. A plan checkout started from the portal doesn't redirect here: after payment, the buyer returns to the portal's My subscription page. Bound into the session and reused for every checkout the buyer launches from the portal.
            refresh_url (str): A URL in your app. A plan checkout started from the portal doesn't redirect here: if the buyer cancels, they return to the portal's plans page. Bound into the session alongside returnUrl.
            session_duration_seconds (int, optional): The lifetime of the hosted session, in seconds, counted from this call. Omit to use the service default. It does not set how long billingPortalUrl works; see expiresAt.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_billing_portal_session_request.CreateBillingPortalSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_billing_portal_session_response.CreateBillingPortalSessionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_billing_portal_session

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_billing_portal_session.async_create_billing_portal_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appmonetization.types.create_billing_portal_session_response.CreateBillingPortalSessionResponse",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.create_billing_portal_session_response

            return capo_appmonetization.types.create_billing_portal_session_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateBillingPortalSession", redact_output=_redact_output
            ),
        )
        input_: capo_appmonetization.types.create_billing_portal_session_request.CreateBillingPortalSessionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "return_url": return_url,
            "refresh_url": refresh_url,
            "scope": scope,
        }
        if session_duration_seconds is not None:
            input_["session_duration_seconds"] = session_duration_seconds
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_metric(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        name: "capo_appmonetization.types.metric_display_name.MetricDisplayName",
        description: "capo_appmonetization.types.metric_description.MetricDescription",
        event_type: "capo_appmonetization.types.source_event_type.SourceEventType",
        unit_name: "capo_appmonetization.types.unit_name.UnitName",
        definition: "capo_appmonetization.types.metric_definition.MetricDefinition",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_appmonetization.types.tag_map.TagMap"] = None,
    ) -> "capo_appmonetization.types.create_metric_response.CreateMetricResponse":
        """Creates a usage metric definition for an app. A metric beyond the Metrics per app quota is refused with ServiceQuotaExceededException.

        Args:
            app_id (str): The ID of the app the metric belongs to.
            name (str): A human-readable display name for the metric (for example, `Riddles Solved`).
            description (str): A description of what the metric measures.
            event_type (str): The event type this metric aggregates. Must match the eventType sent on PutEvent.
            unit_name (str): The unit of measure for the metric (for example, "requests" or "tokens").
            definition (capo_appmonetization.types.metric_definition.MetricDefinition): The aggregation definition: filters, aggregation function, grouping, and period.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            tags (dict[str, str], optional): Optional tags to add to the metric when it is created. Tagging on create also requires permission for appmonetization:TagResource.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.idempotency_conflict_exception.IdempotencyConflictException: The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_metric_request.CreateMetricRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_metric_response.CreateMetricResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_metric

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_metric.async_create_metric(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateMetric")
        )
        input_: capo_appmonetization.types.create_metric_request.CreateMetricRequest = {
            "app_id": app_id,
            "name": name,
            "description": description,
            "event_type": event_type,
            "unit_name": unit_name,
            "definition": definition,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_one_time_checkout_session(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        items: "capo_appmonetization.types.checkout_item_list.CheckoutItemList",
        return_url: "capo_appmonetization.types.url.Url",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.create_one_time_checkout_session_response.CreateOneTimeCheckoutSessionResponse":
        """Creates a checkout session for a one-time purchase of usage packs or add-ons against the user's current subscription, or against the app when the user has no subscription. A one-time purchase always requires payment, so the response returns a checkout URL and a checkout session identifier. To subscribe a user to a plan or change the user's plan, use CreateSubscriptionCheckoutSession.

        Args:
            app_id (str): The ID of the app the purchase is for.
            user_id (str): The ID of the end user making the purchase. Do not include personally identifiable or otherwise sensitive data in this value.
            items (list[capo_appmonetization.types.checkout_item.CheckoutItem]): The purchasables to buy. Each line is a usage pack or add-on and the number of units to buy.
            return_url (str): The URL the buyer's browser is sent to after they complete payment at checkout (the checkout page's success-redirect target). A one-time purchase always requires payment, so there is no cancel-redirect field on this operation.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.service_unavailable_exception.ServiceUnavailableException: The service is temporarily unavailable. Retry the request after the time in retryAfterSeconds.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_one_time_checkout_session_request.CreateOneTimeCheckoutSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_one_time_checkout_session_response.CreateOneTimeCheckoutSessionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_one_time_checkout_session

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_one_time_checkout_session.async_create_one_time_checkout_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateOneTimeCheckoutSession")
        )
        input_: capo_appmonetization.types.create_one_time_checkout_session_request.CreateOneTimeCheckoutSessionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "items": items,
            "return_url": return_url,
            "scope": scope,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_one_time_price(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        definition: "capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_appmonetization.types.tag_map.TagMap"] = None,
    ) -> "capo_appmonetization.types.create_one_time_price_response.CreateOneTimePriceResponse":
        """Creates a one-time price for an app. The one-time price exists on the draft (DRAFT) offering until published.

        Args:
            app_id (str): The ID of the app the one-time price belongs to.
            definition (capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition): The definition of the one-time price to create, including its display name, price, metric, and credited capacity.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            tags (dict[str, str], optional): Optional tags to add to the one-time price when it is created. Tagging on create also requires permission for appmonetization:TagResource.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.idempotency_conflict_exception.IdempotencyConflictException: The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_one_time_price_request.CreateOneTimePriceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_one_time_price_response.CreateOneTimePriceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_one_time_price

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_one_time_price.async_create_one_time_price(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateOneTimePrice")
        )
        input_: capo_appmonetization.types.create_one_time_price_request.CreateOneTimePriceRequest = {
            "app_id": app_id,
            "definition": definition,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_plan(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        definition: "capo_appmonetization.types.plan_definition.PlanDefinition",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_appmonetization.types.tag_map.TagMap"] = None,
    ) -> "capo_appmonetization.types.create_plan_response.CreatePlanResponse":
        """Creates a pricing plan for an app. The plan's identifier is not supplied in the request; AWS App Monetization mints a server-generated planId and returns it on the created plan. The new plan exists on the draft (DRAFT) offering until it is published with PublishDraft.

        Args:
            app_id (str): The ID of the app the plan belongs to.
            definition (capo_appmonetization.types.plan_definition.PlanDefinition): The pricing and packaging definition for the plan. The plan's identifier is not supplied here: CreatePlan mints a server-generated planId and returns it on the created plan.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            tags (dict[str, str], optional): Optional tags to add to the plan when it is created. Tagging on create also requires permission for appmonetization:TagResource.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.idempotency_conflict_exception.IdempotencyConflictException: The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_plan_request.CreatePlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_plan_response.CreatePlanResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_plan

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_plan.async_create_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePlan")
        )
        input_: capo_appmonetization.types.create_plan_request.CreatePlanRequest = {
            "app_id": app_id,
            "definition": definition,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_subscription_checkout_session(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        return_url: "capo_appmonetization.types.url.Url",
        refresh_url: "capo_appmonetization.types.url.Url",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        plan_id: Optional["capo_appmonetization.types.plan_id.PlanId"] = None,
        session_duration_seconds: Optional[
            "capo_appmonetization.types.session_duration_seconds.SessionDurationSeconds"
        ] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.create_subscription_checkout_session_response.CreateSubscriptionCheckoutSessionResponse":
        """Subscribes a user to a plan or changes the user's current plan. The response returns exactly one outcome: payment is required (a checkout URL is returned), payment is not required (an effective date is returned), or, when no plan identifier is provided, plan selection is required (the hosted pricing page URL is returned). To make a one-time purchase of usage packs or add-ons, use CreateOneTimeCheckoutSession.

        Args:
            app_id (str): The ID of the app the subscription is for.
            user_id (str): The ID of the end user being subscribed. Do not include personally identifiable or otherwise sensitive data in this value.
            plan_id (str, optional): The plan to subscribe to or change to. Absent to open the hosted pricing page for the buyer to choose; the response then carries planSelectionRequired.pricingUrl.
            return_url (str): The URL the buyer's browser is sent to after they complete payment at checkout. If the buyer is sent to a hosted checkout page, this is that page's success-redirect target. If you omit `planId`, the buyer chooses a plan on a hosted pricing page. After that checkout, the buyer returns to the hosted pages, not to this URL.
            refresh_url (str): The URL the buyer's browser is sent to if they cancel or abandon the hosted checkout page without completing payment (the checkout page's cancel-redirect target). Point it at a page where the buyer can retry. If you omit `planId`, the buyer chooses a plan on a hosted pricing page. After that checkout, the buyer returns to the hosted pages, not to this URL.
            session_duration_seconds (int, optional): The lifetime of the hosted session, in seconds, counted from this call. Omit to use the service default. It does not set how long pricingUrl works; see expiresAt.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.service_unavailable_exception.ServiceUnavailableException: The service is temporarily unavailable. Retry the request after the time in retryAfterSeconds.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.create_subscription_checkout_session_request.CreateSubscriptionCheckoutSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.create_subscription_checkout_session_response.CreateSubscriptionCheckoutSessionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.create_subscription_checkout_session

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.create_subscription_checkout_session.async_create_subscription_checkout_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appmonetization.types.create_subscription_checkout_session_response.CreateSubscriptionCheckoutSessionResponse",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.create_subscription_checkout_session_response

            return capo_appmonetization.types.create_subscription_checkout_session_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateSubscriptionCheckoutSession", redact_output=_redact_output
            ),
        )
        input_: capo_appmonetization.types.create_subscription_checkout_session_request.CreateSubscriptionCheckoutSessionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "return_url": return_url,
            "refresh_url": refresh_url,
            "scope": scope,
        }
        if plan_id is not None:
            input_["plan_id"] = plan_id
        if session_duration_seconds is not None:
            input_["session_duration_seconds"] = session_duration_seconds
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_app(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        identifier: Optional[
            "capo_appmonetization.types.resource_arn.ResourceArn"
        ] = None,
        scope: Optional["capo_appmonetization.types.request_scope.RequestScope"] = None,
    ) -> "capo_appmonetization.types.delete_app_response.DeleteAppResponse":
        """Deletes an app. If the app's published offering still has plans or metrics, the request fails with a `ConflictException`. Deleting an app that no longer exists returns a `ResourceNotFoundException`.

        Args:
            app_id (str): The ID of the app to delete. You can identify the app by either its ID or its Amazon Resource Name (ARN). If you provide both, they must refer to the same app.
            identifier (str, optional): The Amazon Resource Name (ARN) of the app. You can identify the app by either its ID or its ARN. If you provide both, they must refer to the same app. A sandbox ARN names the app's sandbox; if you also send scope, the two must name the same environment.
            scope (capo_appmonetization.types.request_scope.RequestScope, optional): The environment to act on: live or sandbox. Optional. You can name the environment with this member, with a sandbox resource ARN, or both; if you send both they must name the same environment, or the request is rejected.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.delete_app_request.DeleteAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.delete_app_response.DeleteAppResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.delete_app

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.delete_app.async_delete_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApp")
        )
        input_: capo_appmonetization.types.delete_app_request.DeleteAppRequest = {
            "app_id": app_id
        }
        if identifier is not None:
            input_["identifier"] = identifier
        if scope is not None:
            input_["scope"] = scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_one_time_price(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.delete_one_time_price_response.DeleteOneTimePriceResponse":
        """Deletes a one-time price from an app. This operation is idempotent.

        Args:
            app_id (str): The ID of the app the one-time price belongs to.
            one_time_price_id (str): The ID of the one-time price to delete.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.delete_one_time_price_request.DeleteOneTimePriceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.delete_one_time_price_response.DeleteOneTimePriceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.delete_one_time_price

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.delete_one_time_price.async_delete_one_time_price(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOneTimePrice")
        )
        input_: capo_appmonetization.types.delete_one_time_price_request.DeleteOneTimePriceRequest = {
            "app_id": app_id,
            "one_time_price_id": one_time_price_id,
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_third_party_cost(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        cost_id: "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.delete_third_party_cost_response.DeleteThirdPartyCostResponse":
        """Removes a third-party cost. This operation is idempotent: removing a cost that is already absent still succeeds. A missing or unauthorized parent app returns a ResourceNotFoundException.

        Args:
            app_id (str): The ID of the app.
            cost_id (str): The ID of the cost to remove.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.delete_third_party_cost_request.DeleteThirdPartyCostRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.delete_third_party_cost_response.DeleteThirdPartyCostResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.delete_third_party_cost

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.delete_third_party_cost.async_delete_third_party_cost(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteThirdPartyCost")
        )
        input_: capo_appmonetization.types.delete_third_party_cost_request.DeleteThirdPartyCostRequest = {
            "app_id": app_id,
            "cost_id": cost_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        identifier: Optional[
            "capo_appmonetization.types.resource_arn.ResourceArn"
        ] = None,
        scope: Optional["capo_appmonetization.types.request_scope.RequestScope"] = None,
    ) -> "capo_appmonetization.types.get_app_response.GetAppResponse":
        """Returns the details of an app.

        Args:
            app_id (str): The ID of the app to read. You can identify the app by either its ID or its Amazon Resource Name (ARN). If you provide both, they must refer to the same app.
            identifier (str, optional): The Amazon Resource Name (ARN) of the app. You can identify the app by either its ID or its ARN. If you provide both, they must refer to the same app. A sandbox ARN names the app's sandbox; if you also send scope, the two must name the same environment.
            scope (capo_appmonetization.types.request_scope.RequestScope, optional): The environment to act on: live or sandbox. Optional. You can name the environment with this member, with a sandbox resource ARN, or both; if you send both they must name the same environment, or the request is rejected.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_request.GetAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_response.GetAppResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app.async_get_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApp")
        )
        input_: capo_appmonetization.types.get_app_request.GetAppRequest = {
            "app_id": app_id
        }
        if identifier is not None:
            input_["identifier"] = identifier
        if scope is not None:
            input_["scope"] = scope

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app_infra_cost_summary(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        started_at: "capo_appmonetization.types.timestamp.Timestamp",
        ended_at: "capo_appmonetization.types.timestamp.Timestamp",
        cost_type: "capo_appmonetization.types.cost_type.CostType",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        group_by: Optional[
            "capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension"
        ] = None,
        filter_by: Optional[
            "capo_appmonetization.types.infra_cost_summary_filter_by.InfraCostSummaryFilterBy"
        ] = None,
    ) -> "capo_appmonetization.types.get_app_infra_cost_summary_response.GetAppInfraCostSummaryResponse":
        """Returns infrastructure cost for an app, grouped by service (the default), user, or time. To use this operation, you must also have permission for ce:GetCostAndUsage on your primary billing view.

        Args:
            app_id (str): The ID of the app.
            started_at (datetime.datetime): Start of the reporting window.
            ended_at (datetime.datetime): End of the reporting window. Must be after startedAt, at most 720 hours after it, and not in the future.
            cost_type (capo_appmonetization.types.cost_type.CostType): Specifies which cost data to return.
            group_by (capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension, optional): The breakdown dimension. Defaults to SERVICE when omitted.
            filter_by (dict[capo_appmonetization.types.infra_cost_summary_dimension.InfraCostSummaryDimension, list[str]], optional): Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_infra_cost_summary_request.GetAppInfraCostSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_infra_cost_summary_response.GetAppInfraCostSummaryResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_infra_cost_summary

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_infra_cost_summary.async_get_app_infra_cost_summary(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAppInfraCostSummary")
        )
        input_: capo_appmonetization.types.get_app_infra_cost_summary_request.GetAppInfraCostSummaryRequest = {
            "app_id": app_id,
            "started_at": started_at,
            "ended_at": ended_at,
            "cost_type": cost_type,
            "scope": scope,
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if filter_by is not None:
            input_["filter_by"] = filter_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app_payment_registration(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.get_app_payment_registration_response.GetAppPaymentRegistrationResponse":
        """Returns the current payment registration status and seller profile for an app.

        Args:
            app_id (str): The ID of the app.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_payment_registration_request.GetAppPaymentRegistrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_payment_registration_response.GetAppPaymentRegistrationResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_payment_registration

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_payment_registration.async_get_app_payment_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appmonetization.types.get_app_payment_registration_response.GetAppPaymentRegistrationResponse",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.get_app_payment_registration_response

            return capo_appmonetization.types.get_app_payment_registration_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAppPaymentRegistration", redact_output=_redact_output),
        )
        input_: capo_appmonetization.types.get_app_payment_registration_request.GetAppPaymentRegistrationRequest = {
            "app_id": app_id,
            "scope": scope,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app_revenue_summary(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        period: Optional[
            "capo_appmonetization.types.billing_period.BillingPeriod"
        ] = None,
        group_by: Optional[
            "capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension"
        ] = None,
        filter_by: Optional[
            "capo_appmonetization.types.revenue_summary_filter_by.RevenueSummaryFilterBy"
        ] = None,
    ) -> "capo_appmonetization.types.get_app_revenue_summary_response.GetAppRevenueSummaryResponse":
        """Returns billed revenue for an app for a billing period, grouped by plan.

        Args:
            app_id (str): The ID of the app.
            period (str, optional): The billing period, in "YYYY-MM" form. Defaults to the current month when omitted.
            group_by (capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension, optional): The breakdown dimension. Defaults to PLAN when omitted.
            filter_by (dict[capo_appmonetization.types.revenue_summary_dimension.RevenueSummaryDimension, list[str]], optional): Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_revenue_summary_request.GetAppRevenueSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_revenue_summary_response.GetAppRevenueSummaryResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_revenue_summary

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_revenue_summary.async_get_app_revenue_summary(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAppRevenueSummary")
        )
        input_: capo_appmonetization.types.get_app_revenue_summary_request.GetAppRevenueSummaryRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if period is not None:
            input_["period"] = period
        if group_by is not None:
            input_["group_by"] = group_by
        if filter_by is not None:
            input_["filter_by"] = filter_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app_subscription_summary(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        group_by: Optional[
            "capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension"
        ] = None,
        filter_by: Optional[
            "capo_appmonetization.types.subscription_summary_filter_by.SubscriptionSummaryFilterBy"
        ] = None,
    ) -> "capo_appmonetization.types.get_app_subscription_summary_response.GetAppSubscriptionSummaryResponse":
        """Returns subscription counts for an app, grouped by status (the default) or by plan. The summary contains no subscriber personally identifiable information.

        Args:
            app_id (str): The ID of the app.
            group_by (capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension, optional): The breakdown dimension. Defaults to STATUS when omitted.
            filter_by (dict[capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension, list[str]], optional): Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_subscription_summary_request.GetAppSubscriptionSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_subscription_summary_response.GetAppSubscriptionSummaryResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_subscription_summary

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_subscription_summary.async_get_app_subscription_summary(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAppSubscriptionSummary")
        )
        input_: capo_appmonetization.types.get_app_subscription_summary_request.GetAppSubscriptionSummaryRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if filter_by is not None:
            input_["filter_by"] = filter_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app_usage_summary(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        started_at: "capo_appmonetization.types.timestamp.Timestamp",
        ended_at: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        group_by: Optional[
            "capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension"
        ] = None,
        filter_by: Optional[
            "capo_appmonetization.types.usage_summary_filter_by.UsageSummaryFilterBy"
        ] = None,
    ) -> "capo_appmonetization.types.get_app_usage_summary_response.GetAppUsageSummaryResponse":
        """Returns usage for an app, grouped by metric (the default), user, or time.

        Args:
            app_id (str): The ID of the app.
            started_at (datetime.datetime): Start of the reporting window.
            ended_at (datetime.datetime): End of the reporting window. Must be after startedAt, at most 720 hours after it, and not in the future.
            group_by (capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension, optional): The breakdown dimension. Defaults to METRIC when omitted.
            filter_by (dict[capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension, list[str]], optional): Filter constraints keyed by dimension. A filter dimension may differ from groupBy.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_app_usage_summary_request.GetAppUsageSummaryRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_app_usage_summary_response.GetAppUsageSummaryResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_usage_summary

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_app_usage_summary.async_get_app_usage_summary(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAppUsageSummary")
        )
        input_: capo_appmonetization.types.get_app_usage_summary_request.GetAppUsageSummaryRequest = {
            "app_id": app_id,
            "started_at": started_at,
            "ended_at": ended_at,
            "scope": scope,
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if filter_by is not None:
            input_["filter_by"] = filter_by

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_entitlement_decision(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        event_type: "capo_appmonetization.types.source_event_type.SourceEventType",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        quantity: "capo_appmonetization.types.quantity.Quantity",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        properties: Optional[
            "capo_appmonetization.types.event_properties.EventProperties"
        ] = None,
    ) -> "capo_appmonetization.types.get_entitlement_decision_response.GetEntitlementDecisionResponse":
        """Returns an entitlement decision for a user action, indicating whether the action is allowed and why. It takes the pending event's quantity and properties so the check sizes the decision per metric the way PutEvent counts the event: it applies each metric's filter to the properties, counts 1 for a COUNT metric, and reads the summed or maxed field value for a SUM or MAX metric. The decision is DENY when usage already reached the limit, or when folding this event in would push it past (a SUM or COUNT metric adds the increment to current usage, a MAX metric takes the larger of the two). Send the same eventType, quantity and properties you will send on the event: the check applies the rules PutEvent applies to that event. A SUM or MAX metric that reads a property rejects the check with a ValidationException when the property is missing or not a plain decimal, including when properties are omitted or sent as {}; a metric filter matches only properties that are present, so a filtered metric is skipped for an event with no properties, as PutEvent skips it. It is idempotent, and it may create the user's default-plan subscription on first use.

        Args:
            app_id (str): The ID of the app.
            user_id (str): An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
            event_type (str): The type of action the user is attempting, used to determine the applicable plan capability and quota. Use the same event type you will send on the event.
            scope (capo_appmonetization.types.request_scope.RequestScope): The environment of the app that this operation applies to. Specify live to use the live app, or sandbox to use the app's isolated test environment.
            quantity (str): The number of units the pending action will consume, as a non-negative decimal string (the same Quantity shape PutEvent uses). Send the real amount if known, otherwise your best upper estimate (for example a request's max tokens). Used when a metric counts events or sums or maxes the event quantity itself. The decision is DENY when usage already reached the limit, or when folding this event in would push it past (SUM and COUNT add the increment; MAX takes the larger of current usage and the increment).
            properties (dict[str, str], optional): The same event properties you will send on the event. Each metric's filter is applied to them, and a summed or maxed field value is read from them. Omit them or send {} when the event has none; a metric that sums or maxes a property then rejects the check, as PutEvent rejects the event. Do not include personally identifiable or otherwise sensitive data in these values.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_entitlement_decision_request.GetEntitlementDecisionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_entitlement_decision_response.GetEntitlementDecisionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_entitlement_decision

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_entitlement_decision.async_get_entitlement_decision(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEntitlementDecision")
        )
        input_: capo_appmonetization.types.get_entitlement_decision_request.GetEntitlementDecisionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "event_type": event_type,
            "scope": scope,
            "quantity": quantity,
        }
        if properties is not None:
            input_["properties"] = properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_metric(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        metric_id: "capo_appmonetization.types.metric_id.MetricId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
    ) -> "capo_appmonetization.types.get_metric_response.GetMetricResponse":
        """Returns the details of a metric.

        Args:
            app_id (str): The ID of the app.
            metric_id (str): The ID of the metric to retrieve.
            stage (capo_appmonetization.types.plan_stage.PlanStage, optional): The offering stage to read the metric from: DRAFT (the latest draft) or PUBLISHED (the offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_metric_request.GetMetricRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_metric_response.GetMetricResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_metric

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_metric.async_get_metric(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetMetric")
        )
        input_: capo_appmonetization.types.get_metric_request.GetMetricRequest = {
            "app_id": app_id,
            "metric_id": metric_id,
            "scope": scope,
        }
        if stage is not None:
            input_["stage"] = stage

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_metric_usage(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        started_at: "capo_appmonetization.types.timestamp.Timestamp",
        ended_at: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.get_metric_usage_max_results.GetMetricUsageMaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.get_metric_usage_response.GetMetricUsageResponse":
        """Returns a user's raw per-metric usage over a caller-supplied window. Usage is aggregated by event time with each metric's aggregation function: summed or counted, or the largest value for a MAX metric, in the environment the scope selects (the live app or its sandbox). It returns usage only: it does not resolve the user's plan, apply quota, or attribute usage to a plan. Combine it with GetSubscriptionHistory to compute charges for each plan the user was on, or compare it against a plan's allowance to make an entitlement decision. Usage is read at hour resolution: startedAt is floored to its hour and endedAt is rounded up to the next hour boundary, so the window read can be wider than the requested one. Paginated over the app's metric set: one page of per-metric usage per call, continued with nextToken. The window is fixed across a pagination sequence.

        Args:
            app_id (str): The ID of the app.
            user_id (str): The end user whose usage is read. Do not include personally identifiable or otherwise sensitive data in this value.
            started_at (datetime.datetime): Inclusive start of the reporting window (half-open [startedAt, endedAt)).
            ended_at (datetime.datetime): Exclusive end of the reporting window. Must be after startedAt; the window may span at most 744 hours (31 days, the longest monthly billing period). Must not be in the future beyond a small clock-skew allowance.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. sandbox reads the app's isolated test environment. Usage is kept separately per environment.
            max_results (int, optional): Maximum number of per-metric usage entries to return in this page (1-25, default 25).
            next_token (str, optional): Opaque continuation token from a prior response. The window (startedAt/endedAt) must be unchanged across a pagination sequence.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_metric_usage_request.GetMetricUsageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_metric_usage_response.GetMetricUsageResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_metric_usage

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_metric_usage.async_get_metric_usage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetMetricUsage")
        )
        input_: capo_appmonetization.types.get_metric_usage_request.GetMetricUsageRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "started_at": started_at,
            "ended_at": ended_at,
            "scope": scope,
        }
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

    async def iter_get_metric_usage(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        started_at: "capo_appmonetization.types.timestamp.Timestamp",
        ended_at: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.get_metric_usage_max_results.GetMetricUsageMaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.metric_usage.MetricUsage]":
        _token = next_token
        while True:
            _response = await self.get_metric_usage(
                config_overrides=config_overrides,
                app_id=app_id,
                user_id=user_id,
                started_at=started_at,
                ended_at=ended_at,
                scope=scope,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("usage",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_one_time_price(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> (
        "capo_appmonetization.types.get_one_time_price_response.GetOneTimePriceResponse"
    ):
        """Returns the details of a one-time price.

        Args:
            app_id (str): The ID of the app the one-time price belongs to.
            one_time_price_id (str): The ID of the one-time price to return.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering; sandbox reads the app's draft (what the sandbox runs).

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_one_time_price_request.GetOneTimePriceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_one_time_price_response.GetOneTimePriceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_one_time_price

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_one_time_price.async_get_one_time_price(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOneTimePrice")
        )
        input_: capo_appmonetization.types.get_one_time_price_request.GetOneTimePriceRequest = {
            "app_id": app_id,
            "one_time_price_id": one_time_price_id,
            "scope": scope,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_plan(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        plan_id: "capo_appmonetization.types.plan_id.PlanId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
    ) -> "capo_appmonetization.types.get_plan_response.GetPlanResponse":
        """Returns the details of a plan.

        Args:
            app_id (str): The ID of the app.
            plan_id (str): The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque.
            stage (capo_appmonetization.types.plan_stage.PlanStage, optional): The offering stage to read the plan from: DRAFT (the latest draft) or PUBLISHED (the offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_plan_request.GetPlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_plan_response.GetPlanResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_plan

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_plan.async_get_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPlan")
        )
        input_: capo_appmonetization.types.get_plan_request.GetPlanRequest = {
            "app_id": app_id,
            "plan_id": plan_id,
            "scope": scope,
        }
        if stage is not None:
            input_["stage"] = stage

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_plan_recommendation(
        self,
        *,
        segment: "capo_appmonetization.types.customer_segment.CustomerSegment",
        app_type: "capo_appmonetization.types.plan_recommendation_app_type.PlanRecommendationAppType",
        actions: "capo_appmonetization.types.billable_action_list.BillableActionList",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        app_name: Optional[
            "capo_appmonetization.types.plan_recommendation_app_name.PlanRecommendationAppName"
        ] = None,
        value_kind: Optional["capo_appmonetization.types.value_kind.ValueKind"] = None,
        hourly_rate: Optional[
            "capo_appmonetization.types.hourly_rate.HourlyRate"
        ] = None,
        value_share: Optional[
            "capo_appmonetization.types.value_share.ValueShare"
        ] = None,
        features: Optional[
            "capo_appmonetization.types.feature_scores.FeatureScores"
        ] = None,
        costs: Optional["capo_appmonetization.types.cost_inputs.CostInputs"] = None,
        alternatives: Optional[
            "capo_appmonetization.types.alternative_inputs.AlternativeInputs"
        ] = None,
        market: Optional[
            "capo_appmonetization.types.market_inputs.MarketInputs"
        ] = None,
        plan_options: Optional[
            "capo_appmonetization.types.plan_options.PlanOptions"
        ] = None,
        context: Optional[
            "capo_appmonetization.types.request_context.RequestContext"
        ] = None,
    ) -> "capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse":
        """Returns a recommended pricing model and plan set for an app, calculated from the billable actions, costs, customer types, alternatives and preferences in the request. Built to be called by an agent working with the developer: most inputs are estimates the agent gathers from the app's code and from the developer (who the users are, what an action saves them, what it costs to serve), and each optional member's documentation says what its absence means, so send only the inputs you have a basis for. Stateless: nothing is stored, no app is required, and repeating a request returns the same recommendation unless the service has been updated in between. Every response carries the rendered texts summary and details. Smallest call (MEDIUM confidence): {"segment":"CONSUMER","appType":"DAILY_WORKFLOW","actions":[{"unitCost":0.02,"typicalMonthlyUsage":30,"valuePerUse":0.40}]}.

        Args:
            app_name (str, optional): Display name of the app, used in the rendered text. Absent: `your app`.
            segment (capo_appmonetization.types.customer_segment.CustomerSegment): Who buys the app.
            app_type (capo_appmonetization.types.plan_recommendation_app_type.PlanRecommendationAppType): Kind of app. It sets the service's usage and value benchmarks for this kind of app.
            value_kind (capo_appmonetization.types.value_kind.ValueKind, optional): What kind of value the app gives its users. Absent: PRODUCTIVITY. An experiential app has no time or money value, so with EXPERIENTIAL each of `actions[].minutesSaved`, `actions[].moneySaved`, `actions[].valuePerUse`, `hourlyRate` and `valueShare` that is sent is rejected. With EXPERIENTIAL, no `planOptions.publishedPrice` and no comparables used, a CONSUMER app is valued at the typical monthly price of public apps of its `appType` (there is none for API_WRAPPER), shown as an estimate. That estimate is not used when it is too close to a typical user's usage cost, so the estimate alone never makes the verdict NOT_MONETIZABLE. The estimate exists only for CONSUMER: a PROSUMER or ENTERPRISE experiential app with no `planOptions.publishedPrice` and no usable comparables is priced from cost (verdict COST_ONLY, or COST_NOT_CHECKED when costs are not checked: no `unitCost`, or `costs.source` NONE; confidence LOW).
            actions (list[capo_appmonetization.types.billable_action.BillableAction]): The things that your app charges for, each with its cost to serve, typical usage, and value to a customer. Names must be unique. Give a value basis (`minutesSaved`, `moneySaved` or `valuePerUse`, one per action) on every action or on none: when no action has a value basis and there is no experiential estimate (see `valueKind`), the price is based on cost (and comparables, if opted in, or `planOptions.publishedPrice`) and the confidence is LOW. Give `unitCost` on every action or on none.
            hourly_rate (float, optional): What one hour of a customer's time is worth, in USD: the hourly rate of the person whose time the app saves. Required when any action has `minutesSaved`. There is no default. It is used only with `actions[].minutesSaved`: sent when no action has `minutesSaved`, or with `valueKind` EXPERIENTIAL, it is rejected.
            value_share (float, optional): The most a typical customer would pay for the app, as a share of the time value it saves them (`minutesSaved` / 60 times `hourlyRate`). Above 1 when the minutes understate the value. The value of one use of an action with `minutesSaved` is `minutesSaved` / 60 times `hourlyRate` times the share; the share does not apply to `moneySaved` or `valuePerUse`. When an action's value is above 0, each outside option's `monthlyCost` is also weighed at this share (see `OutsideOption`). Absent: the service's benchmark share. For PROSUMER this value scales the service's benchmark share instead of replacing it. With usable comparables the recommended price uses the service's benchmark share for comparables instead, but this value still sets the price from the app's value alone, which the confidence and the texts compare with. Rejected unless an action's `minutesSaved`, `moneySaved` or `valuePerUse` is above 0 and, besides, an action has `minutesSaved` (0 counts) or an outside option's `monthlyCost` is above 0: otherwise it changes nothing (with no value above 0 there is no value estimate, and an outside option counts in full). Rejected with `valueKind` EXPERIENTIAL.
            features (capo_appmonetization.types.feature_scores.FeatureScores, optional): How this app scores on the characteristics customers decide on, and how much each one matters. Required when a comparable or an outside option in `alternatives` is scored by `features`, and used only then: sent when no comparable and no outside option is scored by `features`, it is rejected. A comparable with `alternatives.comparablesOptIn` OPTED_OUT is validated but not used, so `features` scored only against such comparables is validated with them and changes nothing. Absent: every comparable and outside option is scored by its `quality`.
            costs (capo_appmonetization.types.cost_inputs.CostInputs, optional): Cost inputs beyond each action's `unitCost`: where the costs came from, any costs that could not be priced, fixed monthly cost and target margins. Absent: `costs.source` is inferred from `actions[].unitCost`, and the costs count as complete but unconfirmed (see `costs.unknown`).
            alternatives (capo_appmonetization.types.alternative_inputs.AlternativeInputs, optional): What customers could use instead of the app: comparable apps and what they do without any product. Absent: no comparables (`comparablesOptIn` OPTED_OUT) and no outside options.
            market (capo_appmonetization.types.market_inputs.MarketInputs, optional): Who the customers are, how many there are and, for a deployed app, how many pay today; and any checkout drop-off rates to use instead of the benchmarks. Absent: each member's default (see `MarketInputs`).
            plan_options (capo_appmonetization.types.plan_options.PlanOptions, optional): The pricing model and optional plans to consider, prices to evaluate, and the developer's own price (`publishedPrice`). Absent: each member's default (see `PlanOptions`); the service chooses the pricing model and plans.
            context (capo_appmonetization.types.request_context.RequestContext, optional): Where the inputs came from, and notes on them. Changes no price, plan, verdict or confidence label: only how `summary` and `details` label and word the inputs. Absent: the rendered text uses default labels.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_plan_recommendation

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_plan_recommendation.async_get_plan_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.get_plan_recommendation_request

            return capo_appmonetization.types.get_plan_recommendation_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_appmonetization.types.get_plan_recommendation_response.GetPlanRecommendationResponse",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.get_plan_recommendation_response

            return capo_appmonetization.types.get_plan_recommendation_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetPlanRecommendation",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appmonetization.types.get_plan_recommendation_request.GetPlanRecommendationRequest = {
            "segment": segment,
            "app_type": app_type,
            "actions": actions,
        }
        if app_name is not None:
            input_["app_name"] = app_name
        if value_kind is not None:
            input_["value_kind"] = value_kind
        if hourly_rate is not None:
            input_["hourly_rate"] = hourly_rate
        if value_share is not None:
            input_["value_share"] = value_share
        if features is not None:
            input_["features"] = features
        if costs is not None:
            input_["costs"] = costs
        if alternatives is not None:
            input_["alternatives"] = alternatives
        if market is not None:
            input_["market"] = market
        if plan_options is not None:
            input_["plan_options"] = plan_options
        if context is not None:
            input_["context"] = context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_subscription(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.get_subscription_response.GetSubscriptionResponse":
        """Returns a user's current subscription and any pending change.

        Args:
            app_id (str): The ID of the app.
            user_id (str): An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_subscription_request.GetSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_subscription_response.GetSubscriptionResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_subscription

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_subscription.async_get_subscription(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSubscription")
        )
        input_: capo_appmonetization.types.get_subscription_request.GetSubscriptionRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "scope": scope,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_subscription_history(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        effective_after: Optional[
            "capo_appmonetization.types.timestamp.Timestamp"
        ] = None,
        effective_before: Optional[
            "capo_appmonetization.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.get_subscription_history_response.GetSubscriptionHistoryResponse":
        """Returns the historical subscription records for a user. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            app_id (str): The ID of the app.
            user_id (str): An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
            effective_after (datetime.datetime, optional): Returns records whose effectiveDate is at or after this instant (inclusive).
            effective_before (datetime.datetime, optional): Returns records whose effectiveDate is before this instant (exclusive).
            max_results (int, optional): The maximum number of items to return in a single page.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_subscription_history_request.GetSubscriptionHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_subscription_history_response.GetSubscriptionHistoryResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_subscription_history

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_subscription_history.async_get_subscription_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSubscriptionHistory")
        )
        input_: capo_appmonetization.types.get_subscription_history_request.GetSubscriptionHistoryRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "scope": scope,
        }
        if effective_after is not None:
            input_["effective_after"] = effective_after
        if effective_before is not None:
            input_["effective_before"] = effective_before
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

    async def iter_get_subscription_history(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        effective_after: Optional[
            "capo_appmonetization.types.timestamp.Timestamp"
        ] = None,
        effective_before: Optional[
            "capo_appmonetization.types.timestamp.Timestamp"
        ] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.subscription.Subscription]":
        _token = next_token
        while True:
            _response = await self.get_subscription_history(
                config_overrides=config_overrides,
                app_id=app_id,
                user_id=user_id,
                effective_after=effective_after,
                effective_before=effective_before,
                max_results=max_results,
                next_token=_token,
                scope=scope,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_third_party_cost(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        cost_id: "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.get_third_party_cost_response.GetThirdPartyCostResponse":
        """Returns a single third-party cost by its identifier. An unknown cost identifier returns a ResourceNotFoundException.

        Args:
            app_id (str): The ID of the app.
            cost_id (str): The ID of the cost to return.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.get_third_party_cost_request.GetThirdPartyCostRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.get_third_party_cost_response.GetThirdPartyCostResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.get_third_party_cost

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.get_third_party_cost.async_get_third_party_cost(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetThirdPartyCost")
        )
        input_: capo_appmonetization.types.get_third_party_cost_request.GetThirdPartyCostRequest = {
            "app_id": app_id,
            "cost_id": cost_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_apps(
        self,
        *,
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.list_apps_response.ListAppsResponse":
        """Returns the apps owned by the caller. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            max_results (int, optional): The maximum number of items to return in a single page. Valid range: 1 to 100.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_apps_request.ListAppsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_apps_response.ListAppsResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_apps

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_apps.async_list_apps(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApps")
        )
        input_: capo_appmonetization.types.list_apps_request.ListAppsRequest = {}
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

    async def iter_list_apps(
        self,
        *,
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.app.App]":
        _token = next_token
        while True:
            _response = await self.list_apps(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("apps",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_metrics(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.list_metrics_response.ListMetricsResponse":
        """Returns the metrics for an app. Returns a paginated list; we recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            app_id (str): The ID of the app.
            stage (capo_appmonetization.types.plan_stage.PlanStage, optional): The offering stage to list metrics from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox. A stage with nothing published lists as empty.
            max_results (int, optional): The maximum number of items to return in a single page. Valid range is 1 to 100.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_metrics_request.ListMetricsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_metrics_response.ListMetricsResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_metrics

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_metrics.async_list_metrics(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMetrics")
        )
        input_: capo_appmonetization.types.list_metrics_request.ListMetricsRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if stage is not None:
            input_["stage"] = stage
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

    async def iter_list_metrics(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.metric.Metric]":
        _token = next_token
        while True:
            _response = await self.list_metrics(
                config_overrides=config_overrides,
                app_id=app_id,
                stage=stage,
                max_results=max_results,
                next_token=_token,
                scope=scope,
            )
            _page = _resolve_path(_response, ("metrics",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_one_time_prices(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_appmonetization.types.list_one_time_prices_response.ListOneTimePricesResponse":
        """Lists the one-time prices for an app. Returns a paginated list; use the nextToken value to retrieve additional pages.

        Args:
            app_id (str): The ID of the app whose one-time prices are listed.
            stage (capo_appmonetization.types.plan_stage.PlanStage, optional): The offering stage to list one-time prices from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox.
            max_results (int, optional): The maximum number of one-time prices to return in a single call. To retrieve the remaining results, make another call with the nextToken value that is returned in the response.
            next_token (str, optional): The pagination token that is returned by a previous call. Use it to retrieve the next page of results. Omit this parameter on the first call.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_one_time_prices_request.ListOneTimePricesRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_one_time_prices_response.ListOneTimePricesResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_one_time_prices

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_one_time_prices.async_list_one_time_prices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOneTimePrices")
        )
        input_: capo_appmonetization.types.list_one_time_prices_request.ListOneTimePricesRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if stage is not None:
            input_["stage"] = stage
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

    async def iter_list_one_time_prices(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.one_time_price.OneTimePrice]":
        _token = next_token
        while True:
            _response = await self.list_one_time_prices(
                config_overrides=config_overrides,
                app_id=app_id,
                stage=stage,
                max_results=max_results,
                next_token=_token,
                scope=scope,
            )
            _page = _resolve_path(_response, ("one_time_prices",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_plans(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.list_plans_response.ListPlansResponse":
        """Returns the plans for an app. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            app_id (str): The ID of the app.
            stage (capo_appmonetization.types.plan_stage.PlanStage, optional): Which offering stage to list plans from: DRAFT (the latest authored draft) or PUBLISHED (the published offering customers see). Absent: PUBLISHED when scope=live, DRAFT when scope=sandbox. A stage with nothing published yet lists as empty.
            max_results (int, optional): The maximum number of items to return in a single page. Valid range is 1 to 100.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox. live reads the published offering by default; sandbox reads the app's draft (what the sandbox runs).

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_plans_request.ListPlansRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_plans_response.ListPlansResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_plans

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_plans.async_list_plans(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPlans")
        )
        input_: capo_appmonetization.types.list_plans_request.ListPlansRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if stage is not None:
            input_["stage"] = stage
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

    async def iter_list_plans(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        stage: Optional["capo_appmonetization.types.plan_stage.PlanStage"] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.plan.Plan]":
        _token = next_token
        while True:
            _response = await self.list_plans(
                config_overrides=config_overrides,
                app_id=app_id,
                stage=stage,
                max_results=max_results,
                next_token=_token,
                scope=scope,
            )
            _page = _resolve_path(_response, ("plans",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_subscriptions(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.list_subscriptions_response.ListSubscriptionsResponse":
        """Returns the subscriptions for an app. We recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            app_id (str): The ID of the app.
            max_results (int, optional): The maximum number of items to return in a single page.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_subscriptions_request.ListSubscriptionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_subscriptions_response.ListSubscriptionsResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_subscriptions

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_subscriptions.async_list_subscriptions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSubscriptions")
        )
        input_: capo_appmonetization.types.list_subscriptions_request.ListSubscriptionsRequest = {
            "app_id": app_id,
            "scope": scope,
        }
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

    async def iter_list_subscriptions(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.subscription_summary.SubscriptionSummary]":
        _token = next_token
        while True:
            _response = await self.list_subscriptions(
                config_overrides=config_overrides,
                app_id=app_id,
                max_results=max_results,
                next_token=_token,
                scope=scope,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """Lists the tags on an app, pricing plan, billing metric or one-time price.

        Args:
            resource_arn (str): ARN of the app, pricing plan, billing metric or one-time price whose tags to list.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_appmonetization.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_third_party_costs(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "capo_appmonetization.types.list_third_party_costs_response.ListThirdPartyCostsResponse":
        """Returns the third-party costs for an app. To calculate a total, sum the amount of the returned items; the costs are not prorated. Returns a paginated list; we recommend using pagination to ensure that the operation returns quickly and successfully.

        Args:
            app_id (str): The ID of the app.
            max_results (int, optional): The maximum number of items to return in a single page. Valid range: 1-100.
            next_token (str, optional): An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.list_third_party_costs_request.ListThirdPartyCostsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.list_third_party_costs_response.ListThirdPartyCostsResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.list_third_party_costs

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.list_third_party_costs.async_list_third_party_costs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListThirdPartyCosts")
        )
        input_: capo_appmonetization.types.list_third_party_costs_request.ListThirdPartyCostsRequest = {
            "app_id": app_id
        }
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

    async def iter_list_third_party_costs(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        max_results: Optional[
            "capo_appmonetization.types.max_results.MaxResults"
        ] = None,
        next_token: Optional["capo_appmonetization.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_appmonetization.types.third_party_cost_item.ThirdPartyCostItem]":
        _token = next_token
        while True:
            _response = await self.list_third_party_costs(
                config_overrides=config_overrides,
                app_id=app_id,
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

    async def publish_draft(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.publish_draft_response.PublishDraftResponse":
        """Publishes the app's current draft configuration to live in a single atomic operation. The published configuration includes all plans, metrics, capabilities, usage packs, add-ons, and free trials. A draft with more plans than the Published plans per app quota allows is refused with ServiceQuotaExceededException.

        Args:
            app_id (str): The ID of the app.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.publish_draft_request.PublishDraftRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.publish_draft_response.PublishDraftResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.publish_draft

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.publish_draft.async_publish_draft(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PublishDraft")
        )
        input_: capo_appmonetization.types.publish_draft_request.PublishDraftRequest = {
            "app_id": app_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_aws_service_event(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        service: "capo_appmonetization.types.service_name.ServiceName",
        operation: "capo_appmonetization.types.operation_name.OperationName",
        timestamp: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        quantity: Optional["capo_appmonetization.types.quantity.Quantity"] = None,
        aws_region: Optional["capo_appmonetization.types.region.Region"] = None,
        properties: Optional[
            "capo_appmonetization.types.event_properties.EventProperties"
        ] = None,
    ) -> "capo_appmonetization.types.put_aws_service_event_response.PutAwsServiceEventResponse":
        """Records an AWS service usage event for cost attribution. The event is accepted and processed asynchronously.

        Args:
            app_id (str): The ID of the app.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.
            user_id (str): An opaque identifier that you assign to an end user. Do not include personally identifiable or otherwise sensitive data in this value.
            service (str): The AWS service name that emitted the usage event.
            operation (str): The AWS operation (API action) that produced the usage event.
            quantity (str, optional): A non-negative decimal quantity represented as a string (for example, "1500" or "12.5").
            timestamp (datetime.datetime): The time the event occurred, as an ISO-8601 date-time in UTC (for example, "2026-07-26T15:04:05Z").
            aws_region (str, optional): The AWS Region in which the event occurred.
            properties (dict[str, str], optional): The key/value properties carried on a usage event. Property values can be referenced by metric filters and grouping.
            scope (capo_appmonetization.types.request_scope.RequestScope): The environment of the app that this operation applies to. Specify live to use the live app, or sandbox to use the app's isolated test environment.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.put_aws_service_event_request.PutAwsServiceEventRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.put_aws_service_event_response.PutAwsServiceEventResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.put_aws_service_event

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.put_aws_service_event.async_put_aws_service_event(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAwsServiceEvent")
        )
        input_: capo_appmonetization.types.put_aws_service_event_request.PutAwsServiceEventRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "service": service,
            "operation": operation,
            "timestamp": timestamp,
            "scope": scope,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if quantity is not None:
            input_["quantity"] = quantity
        if aws_region is not None:
            input_["aws_region"] = aws_region
        if properties is not None:
            input_["properties"] = properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_custom_charges(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        charges: "capo_appmonetization.types.custom_charge_list.CustomChargeList",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.put_custom_charges_response.PutCustomChargesResponse":
        """Adds charges that you compute to the end user's next subscription invoice. The charges go to the billing period of the user's current subscription that contains the current time. You don't specify a period. Each charge has a `chargeId` that you choose. If you submit a `chargeId` again in the same billing period, the existing charge is replaced instead of added again. A `chargeId` belongs to the first billing period that accepts it, so use a value that is unique for this user across all billing periods, such as a UUID or your own invoice line ID. The request succeeds or fails as a whole: either every charge is accepted or none is. A successful response means that every charge was accepted. If you submit a `chargeId` after its billing period has ended, the request fails with a `ConflictException`. The charge is already recorded. Don't submit it again under a new `chargeId`, because that bills it twice. A billing period holds at most 100 `chargeId` values for each user. If a request would exceed 100, it fails with a `ServiceQuotaExceededException`. Submitting a `chargeId` that is already in the period doesn't count toward the limit.

        Args:
            app_id (str): The ID of the app.
            user_id (str): The end user these charges bill.
            charges (list[capo_appmonetization.types.custom_charge.CustomCharge]): The custom charges to add to this user's next invoice. Stored at the submitted grain; the service never splits a charge. Accepted all-or-nothing.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.put_custom_charges_request.PutCustomChargesRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.put_custom_charges_response.PutCustomChargesResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.put_custom_charges

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.put_custom_charges.async_put_custom_charges(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutCustomCharges")
        )
        input_: capo_appmonetization.types.put_custom_charges_request.PutCustomChargesRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "charges": charges,
            "scope": scope,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_event(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        user_id: "capo_appmonetization.types.user_id.UserId",
        event_type: "capo_appmonetization.types.source_event_type.SourceEventType",
        quantity: "capo_appmonetization.types.quantity.Quantity",
        timestamp: "capo_appmonetization.types.timestamp.Timestamp",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
        properties: Optional[
            "capo_appmonetization.types.event_properties.EventProperties"
        ] = None,
    ) -> "capo_appmonetization.types.put_event_response.PutEventResponse":
        """Records a usage event for a user of an app. Usage events are the raw input that metrics aggregate.

        Args:
            app_id (str): The ID of the app the event belongs to.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.
            user_id (str): The ID of the end user the event is attributed to. Do not include personally identifiable or otherwise sensitive data in this value.
            event_type (str): The event type. Correlates with the event type of the metrics that aggregate it.
            quantity (str): The amount of usage the event represents, as a non-negative decimal string (for example, "1" or "12.5").
            timestamp (datetime.datetime): The time the event occurred.
            properties (dict[str, str], optional): The key/value properties carried on the event, usable in metric filters and grouping. When a metric sums or takes the max of a property, that property's value must be a plain non-negative decimal (up to 15 digits before the point and 6 after; no sign, exponent, spaces, or commas, for example "1200" or "12.5"), and events that break this are rejected.
            scope (capo_appmonetization.types.request_scope.RequestScope): The environment of the app that this operation applies to: the live app or the app's isolated sandbox test environment.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.put_event_request.PutEventRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.put_event_response.PutEventResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.put_event

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.put_event.async_put_event(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutEvent")
        )
        input_: capo_appmonetization.types.put_event_request.PutEventRequest = {
            "app_id": app_id,
            "user_id": user_id,
            "event_type": event_type,
            "quantity": quantity,
            "timestamp": timestamp,
            "scope": scope,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if properties is not None:
            input_["properties"] = properties

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_third_party_cost(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        label: "capo_appmonetization.types.third_party_cost_label.ThirdPartyCostLabel",
        amount: "capo_appmonetization.types.cost_value.CostValue",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        cost_id: Optional[
            "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId"
        ] = None,
        frequency: Optional[
            "capo_appmonetization.types.third_party_cost_frequency.ThirdPartyCostFrequency"
        ] = None,
        currency: Optional["capo_appmonetization.types.currency.Currency"] = None,
        description: Optional[
            "capo_appmonetization.types.third_party_cost_description.ThirdPartyCostDescription"
        ] = None,
        effective_from: Optional[
            "capo_appmonetization.types.third_party_cost_month.ThirdPartyCostMonth"
        ] = None,
        effective_to: Optional[
            "capo_appmonetization.types.third_party_cost_month.ThirdPartyCostMonth"
        ] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.put_third_party_cost_response.PutThirdPartyCostResponse":
        """Adds or updates a seller-declared third-party (non-AWS) monthly cost for an app. Omit the cost identifier to create a new cost, or supply an existing cost identifier to update it in place. The amount is a flat monthly value, and currency defaults to USD when omitted.

        Args:
            app_id (str): The ID of the app the cost belongs to.
            cost_id (str, optional): The ID of the cost. Omit it to create a new cost, or supply an existing cost ID to update that cost in place.
            label (str): A human-readable label for the cost (for example, "Anthropic API").
            amount (str): A flat monthly amount as a decimal string (for example, "12.50").
            frequency (capo_appmonetization.types.third_party_cost_frequency.ThirdPartyCostFrequency, optional): How often the cost recurs. MONTHLY is the only value today.
            currency (capo_appmonetization.types.currency.Currency, optional): The currency of the amount. Defaults to USD when omitted (USD is the only supported currency).
            description (str, optional): A free-form description of the cost.
            effective_from (str, optional): First month (YYYY-MM) the cost applies in. Absent means the cost has no start month.
            effective_to (str, optional): Last month (YYYY-MM) the cost applies in. Absent means the cost has no end month. When both are present, effectiveFrom must not be after effectiveTo.
            client_token (str, optional): AWS App Monetization does not use this value for this operation. To retry without creating a duplicate cost, pass the `costId` returned by the first call.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.put_third_party_cost_request.PutThirdPartyCostRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.put_third_party_cost_response.PutThirdPartyCostResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.put_third_party_cost

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.put_third_party_cost.async_put_third_party_cost(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutThirdPartyCost")
        )
        input_: capo_appmonetization.types.put_third_party_cost_request.PutThirdPartyCostRequest = {
            "app_id": app_id,
            "label": label,
            "amount": amount,
        }
        if cost_id is not None:
            input_["cost_id"] = cost_id
        if frequency is not None:
            input_["frequency"] = frequency
        if currency is not None:
            input_["currency"] = currency
        if description is not None:
            input_["description"] = description
        if effective_from is not None:
            input_["effective_from"] = effective_from
        if effective_to is not None:
            input_["effective_to"] = effective_to
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_appmonetization.types.tag_map.TagMap",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.tag_resource_response.TagResourceResponse":
        """Adds or overwrites tags on an app, pricing plan, billing metric or one-time price.

        Args:
            resource_arn (str): ARN of the app, pricing plan, billing metric or one-time price to tag.
            tags (dict[str, str]): Tags to add. A tag whose key already exists on the resource has its value overwritten.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.tag_resource

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_appmonetization.types.tag_resource_request.TagResourceRequest = {
            "resource_arn": resource_arn,
            "tags": tags,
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
        resource_arn: "capo_appmonetization.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_appmonetization.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.untag_resource_response.UntagResourceResponse":
        """Removes tags from an app, pricing plan, billing metric or one-time price.

        Args:
            resource_arn (str): ARN of the app, pricing plan, billing metric or one-time price to remove tags from.
            tag_keys (list[str]): Keys of the tags to remove. A key that is not on the resource is ignored.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.untag_resource

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_appmonetization.types.untag_resource_request.UntagResourceRequest = {
            "resource_arn": resource_arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_app(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        name: Optional["capo_appmonetization.types.app_name.AppName"] = None,
        description: Optional[
            "capo_appmonetization.types.app_description.AppDescription"
        ] = None,
        identifier: Optional[
            "capo_appmonetization.types.resource_arn.ResourceArn"
        ] = None,
        scope: Optional["capo_appmonetization.types.request_scope.RequestScope"] = None,
        cost_tracking: Optional[
            "capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration"
        ] = None,
    ) -> "capo_appmonetization.types.update_app_response.UpdateAppResponse":
        """Updates an existing app. This operation is idempotent.

        Args:
            app_id (str): The ID of the app to update. You can identify the app by either its ID or its Amazon Resource Name (ARN). If you provide both, they must refer to the same app.
            name (str, optional): A human-readable display name for the app.
            description (str, optional): The new description. An empty string clears it; omitting the member keeps the current one.
            identifier (str, optional): The Amazon Resource Name (ARN) of the app. You can identify the app by either its ID or its ARN. If you provide both, they must refer to the same app. A sandbox ARN names the app's sandbox; if you also send scope, the two must name the same environment.
            scope (capo_appmonetization.types.request_scope.RequestScope, optional): The environment to act on: live or sandbox. Optional. You can name the environment with this member, with a sandbox resource ARN, or both; if you send both they must name the same environment, or the request is rejected.
            cost_tracking (capo_appmonetization.types.cost_tracking_configuration.CostTrackingConfiguration, optional): Optional cost-tracking configuration: the IAM role AWS App Monetization uses to track this app's AWS costs. Passing a role also requires permission for iam:PassRole on it. You can send it with or without a new name or description.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.update_app_request.UpdateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.update_app_response.UpdateAppResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.update_app

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.update_app.async_update_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApp")
        )
        input_: capo_appmonetization.types.update_app_request.UpdateAppRequest = {
            "app_id": app_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if identifier is not None:
            input_["identifier"] = identifier
        if scope is not None:
            input_["scope"] = scope
        if cost_tracking is not None:
            input_["cost_tracking"] = cost_tracking

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_app_payment_registration(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        scope: "capo_appmonetization.types.request_scope.RequestScope",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        payment_registration_id: Optional[
            "capo_appmonetization.types.payment_registration_id.PaymentRegistrationId"
        ] = None,
        legal_name: Optional["capo_appmonetization.types.legal_name.LegalName"] = None,
        developer_address: Optional[
            "capo_appmonetization.types.developer_address.DeveloperAddress"
        ] = None,
        tax_registration_number: Optional[
            "capo_appmonetization.types.tax_registration_number.TaxRegistrationNumber"
        ] = None,
        email: Optional["capo_appmonetization.types.email.Email"] = None,
        support_email: Optional["capo_appmonetization.types.email.Email"] = None,
        display_name: Optional[
            "capo_appmonetization.types.seller_display_name.SellerDisplayName"
        ] = None,
        support_phone: Optional[
            "capo_appmonetization.types.support_phone.SupportPhone"
        ] = None,
        invoice_logo: Optional[
            "capo_appmonetization.types.invoice_logo.InvoiceLogo"
        ] = None,
        tax_registrations: Optional[
            "capo_appmonetization.types.tax_registration_list.TaxRegistrationList"
        ] = None,
    ) -> "capo_appmonetization.types.update_app_payment_registration_response.UpdateAppPaymentRegistrationResponse":
        """Updates the payment and tax details on an app's payment registration.

        Args:
            app_id (str): The ID of the app whose payment registration is updated.
            payment_registration_id (str, optional): Binds the app to this payment registration, owned by the caller, or rebinds it from another one. Cannot be combined with legal-detail or contact members. Naming the registration the app already holds succeeds without a write.
            legal_name (str, optional): Your registered legal name.
            developer_address (capo_appmonetization.types.developer_address.DeveloperAddress, optional): Your business address.
            tax_registration_number (str, optional): Your tax registration number (for example, VAT, GST, or EIN).
            email (str, optional): Your primary contact email for this registration, distinct from supportEmail (the address shown to customers).
            support_email (str, optional): Your support email address, displayed in the invoice footer.
            display_name (str, optional): Customer-facing name (doing-business-as) shown to buyers on invoices, distinct from legalName.
            support_phone (str, optional): Customer-facing support phone number shown to buyers on invoices.
            invoice_logo (bytes, optional): Logo printed on the seller's invoices: raw PNG or JPEG bytes, up to 100 KiB. The image type is detected from the bytes. Write-only: the logo is not returned by GetAppPaymentRegistration.
            tax_registrations (list[capo_appmonetization.types.tax_registration.TaxRegistration], optional): The jurisdictions where the seller is registered to collect tax.
            scope (capo_appmonetization.types.request_scope.RequestScope): Required. The environment: live or sandbox.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.update_app_payment_registration_request.UpdateAppPaymentRegistrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.update_app_payment_registration_response.UpdateAppPaymentRegistrationResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.update_app_payment_registration

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.update_app_payment_registration.async_update_app_payment_registration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appmonetization.types.update_app_payment_registration_request.UpdateAppPaymentRegistrationRequest",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.update_app_payment_registration_request

            return capo_appmonetization.types.update_app_payment_registration_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_appmonetization.types.update_app_payment_registration_response.UpdateAppPaymentRegistrationResponse",
        ) -> dict[str, Any]:
            import capo_appmonetization.types.update_app_payment_registration_response

            return capo_appmonetization.types.update_app_payment_registration_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAppPaymentRegistration",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appmonetization.types.update_app_payment_registration_request.UpdateAppPaymentRegistrationRequest = {
            "app_id": app_id,
            "scope": scope,
        }
        if payment_registration_id is not None:
            input_["payment_registration_id"] = payment_registration_id
        if legal_name is not None:
            input_["legal_name"] = legal_name
        if developer_address is not None:
            input_["developer_address"] = developer_address
        if tax_registration_number is not None:
            input_["tax_registration_number"] = tax_registration_number
        if email is not None:
            input_["email"] = email
        if support_email is not None:
            input_["support_email"] = support_email
        if display_name is not None:
            input_["display_name"] = display_name
        if support_phone is not None:
            input_["support_phone"] = support_phone
        if invoice_logo is not None:
            input_["invoice_logo"] = invoice_logo
        if tax_registrations is not None:
            input_["tax_registrations"] = tax_registrations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_metric(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        metric_id: "capo_appmonetization.types.metric_id.MetricId",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        name: Optional[
            "capo_appmonetization.types.metric_display_name.MetricDisplayName"
        ] = None,
        description: Optional[
            "capo_appmonetization.types.metric_description.MetricDescription"
        ] = None,
        event_type: Optional[
            "capo_appmonetization.types.source_event_type.SourceEventType"
        ] = None,
        unit_name: Optional["capo_appmonetization.types.unit_name.UnitName"] = None,
        definition: Optional[
            "capo_appmonetization.types.metric_definition.MetricDefinition"
        ] = None,
    ) -> "capo_appmonetization.types.update_metric_response.UpdateMetricResponse":
        """Updates an existing metric. Only a draft metric, one that has never been published, can be modified. After a metric is published, every field is frozen and any update is rejected with a ConflictException. To change a published metric, archive it and create a new metric.

        Args:
            app_id (str): The ID of the app.
            metric_id (str): The ID of the metric to update.
            name (str, optional): A human-readable display name for the metric.
            description (str, optional): A description of what the metric measures.
            event_type (str, optional): The event type this metric aggregates.
            unit_name (str, optional): The unit of measure for the metric (for example, "requests"), in lowercase snake_case.
            definition (capo_appmonetization.types.metric_definition.MetricDefinition, optional): The aggregation definition: filters, aggregation function, grouping, and period.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.update_metric_request.UpdateMetricRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.update_metric_response.UpdateMetricResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.update_metric

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.update_metric.async_update_metric(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateMetric")
        )
        input_: capo_appmonetization.types.update_metric_request.UpdateMetricRequest = {
            "app_id": app_id,
            "metric_id": metric_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if event_type is not None:
            input_["event_type"] = event_type
        if unit_name is not None:
            input_["unit_name"] = unit_name
        if definition is not None:
            input_["definition"] = definition

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_one_time_price(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        one_time_price_id: "capo_appmonetization.types.one_time_price_id.OneTimePriceId",
        definition: "capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
        client_token: Optional[
            "capo_appmonetization.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_appmonetization.types.update_one_time_price_response.UpdateOneTimePriceResponse":
        """Updates the definition of a one-time price. This operation is idempotent.

        Args:
            app_id (str): The ID of the app the one-time price belongs to.
            one_time_price_id (str): The ID of the one-time price to update.
            definition (capo_appmonetization.types.one_time_price_definition.OneTimePriceDefinition): The new definition to apply to the one-time price, including its display name, price, metric, and credited capacity.
            client_token (str, optional): A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.idempotency_conflict_exception.IdempotencyConflictException: The clientToken was reused with a request that differs from the original request. Retry the operation with a new clientToken.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.update_one_time_price_request.UpdateOneTimePriceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.update_one_time_price_response.UpdateOneTimePriceResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.update_one_time_price

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.update_one_time_price.async_update_one_time_price(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateOneTimePrice")
        )
        input_: capo_appmonetization.types.update_one_time_price_request.UpdateOneTimePriceRequest = {
            "app_id": app_id,
            "one_time_price_id": one_time_price_id,
            "definition": definition,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_plan(
        self,
        *,
        app_id: "capo_appmonetization.types.app_id.AppId",
        plan_id: "capo_appmonetization.types.plan_id.PlanId",
        definition: "capo_appmonetization.types.plan_definition.PlanDefinition",
        config_overrides: Optional[AsyncAppMonetizationClientConfig] = None,
    ) -> "capo_appmonetization.types.update_plan_response.UpdatePlanResponse":
        """Updates an existing plan. Only a draft plan, one that has never been published, can be modified. After a plan is published, all of its fields are frozen and any update is rejected with a ConflictException. To change the terms of a published plan, archive it and create a new plan.

        Args:
            app_id (str): The ID of the app.
            plan_id (str): The identifier of the plan. AWS App Monetization generates this value when you create the plan. It is unique within the app and is never reused. Treat it as opaque.
            definition (capo_appmonetization.types.plan_definition.PlanDefinition): The plan's updated pricing and packaging definition.

        Raises:
            capo_appmonetization.errors.access_denied_exception.AccessDeniedException: The caller does not have sufficient permission to perform this action.
            capo_appmonetization.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource, such as a duplicate identifier or a version mismatch. Retrieve the current state of the resource and retry the request.
            capo_appmonetization.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_appmonetization.errors.invalid_configuration_exception.InvalidConfigurationException: The requested configuration is not valid.
            capo_appmonetization.errors.resource_not_found_exception.ResourceNotFoundException: The referenced resource does not exist.
            capo_appmonetization.errors.revision_conflict_exception.RevisionConflictException: The request's revision does not match the resource's current revision. Retry with the current revision.
            capo_appmonetization.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_appmonetization.errors.throttling_exception.ThrottlingException: The request was denied due to request throttling.
            capo_appmonetization.errors.validation_exception.ValidationException: The request failed input validation.
            capo_appmonetization.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appmonetization.types.update_plan_request.UpdatePlanRequest]",
        ) -> AsyncOperationResponse[
            "capo_appmonetization.types.update_plan_response.UpdatePlanResponse"
        ]:
            import capo_appmonetization._operations.aws_monetization_ai_front_end.update_plan

            (
                output,
                http_response,
            ) = await capo_appmonetization._operations.aws_monetization_ai_front_end.update_plan.async_update_plan(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePlan")
        )
        input_: capo_appmonetization.types.update_plan_request.UpdatePlanRequest = {
            "app_id": app_id,
            "plan_id": plan_id,
            "definition": definition,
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
