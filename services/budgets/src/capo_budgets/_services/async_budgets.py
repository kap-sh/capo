"""Generated from Smithy shape ``com.amazonaws.budgets#AWSBudgetServiceGateway``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_budgets._auth._signers
import capo_budgets._auth._sigv4
from capo_budgets._auth._identity import Credentials
from capo_budgets._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_budgets._auth._zapros_handler import AuthMiddleware
from capo_budgets._pagination import resolve_path as _resolve_path
from capo_budgets._services._aws_config import aaws_config
from capo_budgets._services._pipeline import (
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
    import capo_budgets.types.account_id
    import capo_budgets.types.action
    import capo_budgets.types.action_history
    import capo_budgets.types.action_id
    import capo_budgets.types.action_threshold
    import capo_budgets.types.action_type
    import capo_budgets.types.amazon_resource_name
    import capo_budgets.types.approval_model
    import capo_budgets.types.budget
    import capo_budgets.types.budget_name
    import capo_budgets.types.budget_notifications_for_account
    import capo_budgets.types.create_budget_action_request
    import capo_budgets.types.create_budget_action_response
    import capo_budgets.types.create_budget_request
    import capo_budgets.types.create_budget_response
    import capo_budgets.types.create_notification_request
    import capo_budgets.types.create_notification_response
    import capo_budgets.types.create_subscriber_request
    import capo_budgets.types.create_subscriber_response
    import capo_budgets.types.definition
    import capo_budgets.types.delete_budget_action_request
    import capo_budgets.types.delete_budget_action_response
    import capo_budgets.types.delete_budget_request
    import capo_budgets.types.delete_budget_response
    import capo_budgets.types.delete_notification_request
    import capo_budgets.types.delete_notification_response
    import capo_budgets.types.delete_subscriber_request
    import capo_budgets.types.delete_subscriber_response
    import capo_budgets.types.describe_budget_action_histories_request
    import capo_budgets.types.describe_budget_action_histories_response
    import capo_budgets.types.describe_budget_action_request
    import capo_budgets.types.describe_budget_action_response
    import capo_budgets.types.describe_budget_actions_for_account_request
    import capo_budgets.types.describe_budget_actions_for_account_response
    import capo_budgets.types.describe_budget_actions_for_budget_request
    import capo_budgets.types.describe_budget_actions_for_budget_response
    import capo_budgets.types.describe_budget_notifications_for_account_request
    import capo_budgets.types.describe_budget_notifications_for_account_response
    import capo_budgets.types.describe_budget_performance_history_request
    import capo_budgets.types.describe_budget_performance_history_response
    import capo_budgets.types.describe_budget_request
    import capo_budgets.types.describe_budget_response
    import capo_budgets.types.describe_budget_spend_for_principal_request
    import capo_budgets.types.describe_budget_spend_for_principal_response
    import capo_budgets.types.describe_budget_spend_request
    import capo_budgets.types.describe_budget_spend_response
    import capo_budgets.types.describe_budgets_request
    import capo_budgets.types.describe_budgets_response
    import capo_budgets.types.describe_notifications_for_budget_request
    import capo_budgets.types.describe_notifications_for_budget_response
    import capo_budgets.types.describe_subscribers_for_notification_request
    import capo_budgets.types.describe_subscribers_for_notification_response
    import capo_budgets.types.execute_budget_action_request
    import capo_budgets.types.execute_budget_action_response
    import capo_budgets.types.execution_type
    import capo_budgets.types.expression
    import capo_budgets.types.generic_string
    import capo_budgets.types.group_definitions
    import capo_budgets.types.list_tags_for_resource_request
    import capo_budgets.types.list_tags_for_resource_response
    import capo_budgets.types.max_results
    import capo_budgets.types.max_results_budget_notifications
    import capo_budgets.types.max_results_describe_budgets
    import capo_budgets.types.metrics_filter
    import capo_budgets.types.notification
    import capo_budgets.types.notification_type
    import capo_budgets.types.notification_with_subscribers_list
    import capo_budgets.types.nullable_boolean
    import capo_budgets.types.per_budget_spend_item
    import capo_budgets.types.resource_tag_key_list
    import capo_budgets.types.resource_tag_list
    import capo_budgets.types.role_arn
    import capo_budgets.types.spend_group
    import capo_budgets.types.spend_pagination_token
    import capo_budgets.types.spend_principal
    import capo_budgets.types.subscriber
    import capo_budgets.types.subscribers
    import capo_budgets.types.tag_resource_request
    import capo_budgets.types.tag_resource_response
    import capo_budgets.types.time_period
    import capo_budgets.types.untag_resource_request
    import capo_budgets.types.untag_resource_response
    import capo_budgets.types.update_budget_action_request
    import capo_budgets.types.update_budget_action_response
    import capo_budgets.types.update_budget_request
    import capo_budgets.types.update_budget_response
    import capo_budgets.types.update_notification_request
    import capo_budgets.types.update_notification_response
    import capo_budgets.types.update_subscriber_request
    import capo_budgets.types.update_subscriber_response


class AsyncBudgetsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncBudgetsClient:
    """A client for the ``Budgets`` service.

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
        self._config = AsyncBudgetsClientConfig(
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
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncBudgetsClientConfig = config_overrides or {}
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

    async def create_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget: "capo_budgets.types.budget.Budget",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        notifications_with_subscribers: Optional[
            "capo_budgets.types.notification_with_subscribers_list.NotificationWithSubscribersList"
        ] = None,
        resource_tags: Optional[
            "capo_budgets.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_budgets.types.create_budget_response.CreateBudgetResponse":
        """<p>Creates a budget and, if included, notifications and subscribers. </p> <important> <p>Only one of <code>BudgetLimit</code> or <code>PlannedBudgetLimits</code> can be present in the syntax at one time. Use the syntax that matches your use case. The Request Syntax section shows the <code>BudgetLimit</code> syntax. For <code>PlannedBudgetLimits</code>, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_CreateBudget.html#API_CreateBudget_Examples">Examples</a> section.</p> <p>Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either <code>FilterExpression</code> and <code>Metrics</code> or <code>CostFilters</code> and <code>CostTypes</code>, not both or a different combination. We recommend using <code>FilterExpression</code> and <code>Metrics</code> as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the <code>FilterExpression</code>/<code>Metrics</code> syntax.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget.</p>
            budget (capo_budgets.types.budget.Budget): <p>The budget object that you want to create.</p>
            notifications_with_subscribers (list[capo_budgets.types.notification_with_subscribers.NotificationWithSubscribers], optional): <p>A notification that you want to associate with a budget. A budget can have up to five notifications, and each notification can have one SNS subscriber and up to 10 email subscribers. If you include notifications and subscribers in your <code>CreateBudget</code> call, Amazon Web Services creates the notifications and subscribers for you.</p>
            resource_tags (list[capo_budgets.types.resource_tag.ResourceTag], optional): <p>An optional list of tags to associate with the specified budget. Each tag consists of a key and a value, and each key must be unique for the resource.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be HEALTHY to perform this action. Try again when the status is HEALTHY. </p>
            capo_budgets.errors.creation_limit_exceeded_exception.CreationLimitExceededException: <p>You've exceeded the notification or subscriber limit.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You've reached a Service Quota limit on this resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.create_budget_request.CreateBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.create_budget_response.CreateBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.create_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.create_budget.async_create_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.create_budget_request.CreateBudgetRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.create_budget_request

            return capo_budgets.types.create_budget_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBudget", redact_input=_redact_input),
        )
        input_: capo_budgets.types.create_budget_request.CreateBudgetRequest = {
            "account_id": account_id,
            "budget": budget,
        }
        if notifications_with_subscribers is not None:
            input_["notifications_with_subscribers"] = notifications_with_subscribers
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_budget_action(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification_type: "capo_budgets.types.notification_type.NotificationType",
        action_type: "capo_budgets.types.action_type.ActionType",
        action_threshold: "capo_budgets.types.action_threshold.ActionThreshold",
        definition: "capo_budgets.types.definition.Definition",
        execution_role_arn: "capo_budgets.types.role_arn.RoleArn",
        approval_model: "capo_budgets.types.approval_model.ApprovalModel",
        subscribers: "capo_budgets.types.subscribers.Subscribers",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        resource_tags: Optional[
            "capo_budgets.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_budgets.types.create_budget_action_response.CreateBudgetActionResponse":
        """<p> Creates a budget action. </p>

        Args:
            action_type (capo_budgets.types.action_type.ActionType): <p> The type of action. This defines the type of tasks that can be carried out by this action. This field also determines the format for definition. </p>
            execution_role_arn (str): <p> The role passed for action execution and reversion. Roles and actions must be in the same account. </p>
            approval_model (capo_budgets.types.approval_model.ApprovalModel): <p> This specifies if the action needs manual or automatic approval. </p>
            resource_tags (list[capo_budgets.types.resource_tag.ResourceTag], optional): <p>An optional list of tags to associate with the specified budget action. Each tag consists of a key and a value, and each key must be unique for the resource.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.creation_limit_exceeded_exception.CreationLimitExceededException: <p>You've exceeded the notification or subscriber limit.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You've reached a Service Quota limit on this resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.create_budget_action_request.CreateBudgetActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.create_budget_action_response.CreateBudgetActionResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.create_budget_action

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.create_budget_action.async_create_budget_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.create_budget_action_request.CreateBudgetActionRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.create_budget_action_request

            return capo_budgets.types.create_budget_action_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateBudgetAction", redact_input=_redact_input),
        )
        input_: capo_budgets.types.create_budget_action_request.CreateBudgetActionRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification_type": notification_type,
            "action_type": action_type,
            "action_threshold": action_threshold,
            "definition": definition,
            "execution_role_arn": execution_role_arn,
            "approval_model": approval_model,
            "subscribers": subscribers,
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

    async def create_notification(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        subscribers: "capo_budgets.types.subscribers.Subscribers",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.create_notification_response.CreateNotificationResponse":
        """<p>Creates a notification. You must create the budget before you create the associated notification.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget that you want to create a notification for.</p>
            budget_name (str): <p>The name of the budget that you want Amazon Web Services to notify you about. Budget names must be unique within an account.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification that you want to create.</p>
            subscribers (list[capo_budgets.types.subscriber.Subscriber]): <p>A list of subscribers that you want to associate with the notification. Each notification can have one SNS subscriber and up to 10 email subscribers.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.creation_limit_exceeded_exception.CreationLimitExceededException: <p>You've exceeded the notification or subscriber limit.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.create_notification_request.CreateNotificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.create_notification_response.CreateNotificationResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.create_notification

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.create_notification.async_create_notification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.create_notification_request.CreateNotificationRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.create_notification_request

            return capo_budgets.types.create_notification_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateNotification", redact_input=_redact_input),
        )
        input_: capo_budgets.types.create_notification_request.CreateNotificationRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
            "subscribers": subscribers,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_subscriber(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        subscriber: "capo_budgets.types.subscriber.Subscriber",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.create_subscriber_response.CreateSubscriberResponse":
        """<p>Creates a subscriber. You must create the associated budget and notification before you create the subscriber.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget that you want to create a subscriber for.</p>
            budget_name (str): <p>The name of the budget that you want to subscribe to. Budget names must be unique within an account.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification that you want to create a subscriber for.</p>
            subscriber (capo_budgets.types.subscriber.Subscriber): <p>The subscriber that you want to associate with a budget notification.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.creation_limit_exceeded_exception.CreationLimitExceededException: <p>You've exceeded the notification or subscriber limit.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.create_subscriber_request.CreateSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.create_subscriber_response.CreateSubscriberResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.create_subscriber

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.create_subscriber.async_create_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.create_subscriber_request.CreateSubscriberRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.create_subscriber_request

            return capo_budgets.types.create_subscriber_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateSubscriber", redact_input=_redact_input),
        )
        input_: capo_budgets.types.create_subscriber_request.CreateSubscriberRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
            "subscriber": subscriber,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.delete_budget_response.DeleteBudgetResponse":
        """<p>Deletes a budget. You can delete your budget at any time.</p> <important> <p>Deleting a budget also deletes the notifications and subscribers that are associated with that budget.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget that you want to delete.</p>
            budget_name (str): <p>The name of the budget that you want to delete.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.delete_budget_request.DeleteBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.delete_budget_response.DeleteBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.delete_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.delete_budget.async_delete_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBudget")
        )
        input_: capo_budgets.types.delete_budget_request.DeleteBudgetRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_budget_action(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.delete_budget_action_response.DeleteBudgetActionResponse":
        """<p> Deletes a budget action. </p>

        Args:
            action_id (str): <p> A system-generated universally unique identifier (UUID) for the action. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.resource_locked_exception.ResourceLockedException: <p>The request was received and recognized by the server, but the server rejected that particular method for the requested resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.delete_budget_action_request.DeleteBudgetActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.delete_budget_action_response.DeleteBudgetActionResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.delete_budget_action

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.delete_budget_action.async_delete_budget_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.delete_budget_action_response.DeleteBudgetActionResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.delete_budget_action_response

            return capo_budgets.types.delete_budget_action_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteBudgetAction", redact_output=_redact_output),
        )
        input_: capo_budgets.types.delete_budget_action_request.DeleteBudgetActionRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "action_id": action_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_notification(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.delete_notification_response.DeleteNotificationResponse":
        """<p>Deletes a notification.</p> <important> <p>Deleting a notification also deletes the subscribers that are associated with the notification.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose notification you want to delete.</p>
            budget_name (str): <p>The name of the budget whose notification you want to delete.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification that you want to delete.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.delete_notification_request.DeleteNotificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.delete_notification_response.DeleteNotificationResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.delete_notification

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.delete_notification.async_delete_notification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNotification")
        )
        input_: capo_budgets.types.delete_notification_request.DeleteNotificationRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_subscriber(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        subscriber: "capo_budgets.types.subscriber.Subscriber",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.delete_subscriber_response.DeleteSubscriberResponse":
        """<p>Deletes a subscriber.</p> <important> <p>Deleting the last subscriber to a notification also deletes the notification.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose subscriber you want to delete.</p>
            budget_name (str): <p>The name of the budget whose subscriber you want to delete.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification whose subscriber you want to delete.</p>
            subscriber (capo_budgets.types.subscriber.Subscriber): <p>The subscriber that you want to delete.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.delete_subscriber_request.DeleteSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.delete_subscriber_response.DeleteSubscriberResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.delete_subscriber

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.delete_subscriber.async_delete_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.delete_subscriber_request.DeleteSubscriberRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.delete_subscriber_request

            return capo_budgets.types.delete_subscriber_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteSubscriber", redact_input=_redact_input),
        )
        input_: capo_budgets.types.delete_subscriber_request.DeleteSubscriberRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
            "subscriber": subscriber,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        show_filter_expression: Optional[
            "capo_budgets.types.nullable_boolean.NullableBoolean"
        ] = None,
    ) -> "capo_budgets.types.describe_budget_response.DescribeBudgetResponse":
        """<p>Describes a budget.</p> <important> <p>The Request Syntax section shows the <code>BudgetLimit</code> syntax. For <code>PlannedBudgetLimits</code>, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_DescribeBudget.html#API_DescribeBudget_Examples">Examples</a> section.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget that you want a description of.</p>
            budget_name (str): <p>The name of the budget that you want a description of.</p>
            show_filter_expression (bool, optional): <p>Specifies whether the response includes the filter expression associated with the budget. By showing the filter expression, you can see detailed filtering logic applied to the budget, such as Amazon Web Services services or tags that are being tracked.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_request.DescribeBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_response.DescribeBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget.async_describe_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_response.DescribeBudgetResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_response

            return capo_budgets.types.describe_budget_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeBudget", redact_output=_redact_output),
        )
        input_: capo_budgets.types.describe_budget_request.DescribeBudgetRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
        }
        if show_filter_expression is not None:
            input_["show_filter_expression"] = show_filter_expression

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_budget_action(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.describe_budget_action_response.DescribeBudgetActionResponse":
        """<p> Describes a budget action detail. </p>

        Args:
            action_id (str): <p> A system-generated universally unique identifier (UUID) for the action. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_action_request.DescribeBudgetActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_action_response.DescribeBudgetActionResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_action

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_action.async_describe_budget_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_action_response.DescribeBudgetActionResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_action_response

            return capo_budgets.types.describe_budget_action_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeBudgetAction", redact_output=_redact_output),
        )
        input_: capo_budgets.types.describe_budget_action_request.DescribeBudgetActionRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "action_id": action_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_budget_action_histories(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        time_period: Optional["capo_budgets.types.time_period.TimePeriod"] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "capo_budgets.types.describe_budget_action_histories_response.DescribeBudgetActionHistoriesResponse":
        """<p> Describes a budget action history detail. </p>

        Args:
            action_id (str): <p> A system-generated universally unique identifier (UUID) for the action. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_action_histories_request.DescribeBudgetActionHistoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_action_histories_response.DescribeBudgetActionHistoriesResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_action_histories

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_action_histories.async_describe_budget_action_histories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_action_histories_response.DescribeBudgetActionHistoriesResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_action_histories_response

            return capo_budgets.types.describe_budget_action_histories_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetActionHistories", redact_output=_redact_output
            ),
        )
        input_: capo_budgets.types.describe_budget_action_histories_request.DescribeBudgetActionHistoriesRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "action_id": action_id,
        }
        if time_period is not None:
            input_["time_period"] = time_period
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

    async def iter_describe_budget_action_histories(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        time_period: Optional["capo_budgets.types.time_period.TimePeriod"] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "AsyncIterator[capo_budgets.types.action_history.ActionHistory]":
        _token = next_token
        while True:
            _response = await self.describe_budget_action_histories(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                action_id=action_id,
                time_period=time_period,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("action_histories",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_actions_for_account(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "capo_budgets.types.describe_budget_actions_for_account_response.DescribeBudgetActionsForAccountResponse":
        """<p> Describes all of the budget actions for an account. </p>

        Args:
            metrics (list[capo_budgets.types.metric.Metric], optional): <p> The metrics to filter by. If you specify this parameter, the response includes only the actions for budgets that use one of the specified metrics. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_actions_for_account_request.DescribeBudgetActionsForAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_actions_for_account_response.DescribeBudgetActionsForAccountResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_actions_for_account

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_actions_for_account.async_describe_budget_actions_for_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_actions_for_account_response.DescribeBudgetActionsForAccountResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_actions_for_account_response

            return capo_budgets.types.describe_budget_actions_for_account_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetActionsForAccount", redact_output=_redact_output
            ),
        )
        input_: capo_budgets.types.describe_budget_actions_for_account_request.DescribeBudgetActionsForAccountRequest = {
            "account_id": account_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if metrics is not None:
            input_["metrics"] = metrics

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_budget_actions_for_account(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "AsyncIterator[capo_budgets.types.action.Action]":
        _token = next_token
        while True:
            _response = await self.describe_budget_actions_for_account(
                config_overrides=config_overrides,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
                metrics=metrics,
            )
            _page = _resolve_path(_response, ("actions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_actions_for_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "capo_budgets.types.describe_budget_actions_for_budget_response.DescribeBudgetActionsForBudgetResponse":
        """<p> Describes all of the budget actions for a budget. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_actions_for_budget_request.DescribeBudgetActionsForBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_actions_for_budget_response.DescribeBudgetActionsForBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_actions_for_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_actions_for_budget.async_describe_budget_actions_for_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_actions_for_budget_response.DescribeBudgetActionsForBudgetResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_actions_for_budget_response

            return capo_budgets.types.describe_budget_actions_for_budget_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetActionsForBudget", redact_output=_redact_output
            ),
        )
        input_: capo_budgets.types.describe_budget_actions_for_budget_request.DescribeBudgetActionsForBudgetRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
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

    async def iter_describe_budget_actions_for_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "AsyncIterator[capo_budgets.types.action.Action]":
        _token = next_token
        while True:
            _response = await self.describe_budget_actions_for_budget(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("actions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_notifications_for_account(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_budget_notifications.MaxResultsBudgetNotifications"
        ] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "capo_budgets.types.describe_budget_notifications_for_account_response.DescribeBudgetNotificationsForAccountResponse":
        """<p> Lists the budget names and notifications that are associated with an account. </p>

        Args:
            max_results (int, optional): <p> An integer that represents how many budgets a paginated response contains. The default is 50. </p>
            metrics (list[capo_budgets.types.metric.Metric], optional): <p>The metrics to filter by. If you specify this parameter, the response includes only the notifications for budgets that use one of the specified metrics.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_notifications_for_account_request.DescribeBudgetNotificationsForAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_notifications_for_account_response.DescribeBudgetNotificationsForAccountResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_notifications_for_account

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_notifications_for_account.async_describe_budget_notifications_for_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeBudgetNotificationsForAccount")
        )
        input_: capo_budgets.types.describe_budget_notifications_for_account_request.DescribeBudgetNotificationsForAccountRequest = {
            "account_id": account_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if metrics is not None:
            input_["metrics"] = metrics

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_budget_notifications_for_account(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_budget_notifications.MaxResultsBudgetNotifications"
        ] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "AsyncIterator[capo_budgets.types.budget_notifications_for_account.BudgetNotificationsForAccount]":
        _token = next_token
        while True:
            _response = await self.describe_budget_notifications_for_account(
                config_overrides=config_overrides,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
                metrics=metrics,
            )
            _page = _resolve_path(_response, ("budget_notifications_for_account",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_performance_history(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        time_period: Optional["capo_budgets.types.time_period.TimePeriod"] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "capo_budgets.types.describe_budget_performance_history_response.DescribeBudgetPerformanceHistoryResponse":
        """<p>Describes the history for <code>DAILY</code>, <code>MONTHLY</code>, and <code>QUARTERLY</code> budgets. Budget history isn't available for <code>ANNUAL</code> budgets.</p>

        Args:
            time_period (capo_budgets.types.time_period.TimePeriod, optional): <p>Retrieves how often the budget went into an <code>ALARM</code> state for the specified time period.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be HEALTHY to perform this action. Try again when the status is HEALTHY. </p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_performance_history_request.DescribeBudgetPerformanceHistoryRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_performance_history_response.DescribeBudgetPerformanceHistoryResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_performance_history

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_performance_history.async_describe_budget_performance_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budget_performance_history_response.DescribeBudgetPerformanceHistoryResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_performance_history_response

            return capo_budgets.types.describe_budget_performance_history_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetPerformanceHistory", redact_output=_redact_output
            ),
        )
        input_: capo_budgets.types.describe_budget_performance_history_request.DescribeBudgetPerformanceHistoryRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
        }
        if time_period is not None:
            input_["time_period"] = time_period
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

    async def iter_describe_budget_performance_history(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        time_period: Optional["capo_budgets.types.time_period.TimePeriod"] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "AsyncIterator[capo_budgets.types.describe_budget_performance_history_response.DescribeBudgetPerformanceHistoryResponse]":
        _token = next_token
        while True:
            _response = await self.describe_budget_performance_history(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                time_period=time_period,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budgets(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        show_filter_expression: Optional[
            "capo_budgets.types.nullable_boolean.NullableBoolean"
        ] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "capo_budgets.types.describe_budgets_response.DescribeBudgetsResponse":
        """<p>Lists the budgets that are associated with an account.</p> <important> <p>The Request Syntax section shows the <code>BudgetLimit</code> syntax. For <code>PlannedBudgetLimits</code>, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_DescribeBudgets.html#API_DescribeBudgets_Examples">Examples</a> section.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budgets that you want to describe.</p>
            max_results (int, optional): <p>An integer that represents how many budgets a paginated response contains. The default is 100.</p>
            next_token (str, optional): <p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>
            show_filter_expression (bool, optional): <p>Specifies whether the response includes the filter expression associated with the budgets. By showing the filter expression, you can see detailed filtering logic applied to the budgets, such as Amazon Web Services services or tags that are being tracked.</p>
            metrics (list[capo_budgets.types.metric.Metric], optional): <p>The metrics to filter by. If you specify this parameter, the response includes only budgets that use one of the specified metrics.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budgets_request.DescribeBudgetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budgets_response.DescribeBudgetsResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budgets

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budgets.async_describe_budgets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_budgets_response.DescribeBudgetsResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budgets_response

            return capo_budgets.types.describe_budgets_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeBudgets", redact_output=_redact_output),
        )
        input_: capo_budgets.types.describe_budgets_request.DescribeBudgetsRequest = {
            "account_id": account_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if show_filter_expression is not None:
            input_["show_filter_expression"] = show_filter_expression
        if metrics is not None:
            input_["metrics"] = metrics

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_budgets(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
        show_filter_expression: Optional[
            "capo_budgets.types.nullable_boolean.NullableBoolean"
        ] = None,
        metrics: Optional["capo_budgets.types.metrics_filter.MetricsFilter"] = None,
    ) -> "AsyncIterator[capo_budgets.types.budget.Budget]":
        _token = next_token
        while True:
            _response = await self.describe_budgets(
                config_overrides=config_overrides,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
                show_filter_expression=show_filter_expression,
                metrics=metrics,
            )
            _page = _resolve_path(_response, ("budgets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_spend(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        group_by: Optional[
            "capo_budgets.types.group_definitions.GroupDefinitions"
        ] = None,
        filter_expression: Optional["capo_budgets.types.expression.Expression"] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional[
            "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
        ] = None,
    ) -> (
        "capo_budgets.types.describe_budget_spend_response.DescribeBudgetSpendResponse"
    ):
        """<p>Describes the spend of a budget for the budget's current period. Use this operation with a budget that uses the <code>PublicOnDemandCost</code> or <code>EstimatedContractedCost</code> metric.</p> <p>By default, the response has one row for each budget limit. If the budget has <code>BudgetLimitDimensions</code>, set <code>GroupBy</code> to the budget's <code>SpendAttributions</code> key to get one row for each principal instead. Use <code>FilterExpression</code> to return only some principals. Rows are sorted by spend, from highest to lowest.</p> <p>Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget.</p>
            budget_name (str): <p>The name of the budget whose spend you want to describe.</p>
            group_by (list[capo_budgets.types.group_definition.GroupDefinition], optional): <p>How to group the spend. You can specify no entry or one entry. To get one row for each principal, specify one <code>DIMENSION</code> entry whose key is the budget's <code>SpendAttributions</code> value. If you don't specify <code>GroupBy</code>, the response uses the budget's <code>BudgetLimitDimensions</code>.</p>
            filter_expression (capo_budgets.types.expression.Expression, optional): <p>The principals to return spend for. Specify one <code>Dimensions</code> clause whose key is the budget's <code>SpendAttributions</code> value, with the <code>EQUALS</code> match option and 1 to 20 principal IDs. If you don't specify <code>FilterExpression</code>, Amazon Web Services Budgets returns spend for every principal that has spend in the budget.</p>
            max_results (int, optional): <p>The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify <code>MaxResults</code>, the default is 100.</p>
            next_token (str, optional): <p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_spend_request.DescribeBudgetSpendRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_spend_response.DescribeBudgetSpendResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_spend

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_spend.async_describe_budget_spend(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.describe_budget_spend_request.DescribeBudgetSpendRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_spend_request

            return capo_budgets.types.describe_budget_spend_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_budgets.types.describe_budget_spend_response.DescribeBudgetSpendResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_spend_response

            return capo_budgets.types.describe_budget_spend_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetSpend",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_budgets.types.describe_budget_spend_request.DescribeBudgetSpendRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
        }
        if group_by is not None:
            input_["group_by"] = group_by
        if filter_expression is not None:
            input_["filter_expression"] = filter_expression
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

    async def iter_describe_budget_spend(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        group_by: Optional[
            "capo_budgets.types.group_definitions.GroupDefinitions"
        ] = None,
        filter_expression: Optional["capo_budgets.types.expression.Expression"] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional[
            "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_budgets.types.spend_group.SpendGroup]":
        _token = next_token
        while True:
            _response = await self.describe_budget_spend(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                group_by=group_by,
                filter_expression=filter_expression,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("spend_by_group",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_budget_spend_for_principal(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        principal: "capo_budgets.types.spend_principal.SpendPrincipal",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional[
            "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
        ] = None,
    ) -> "capo_budgets.types.describe_budget_spend_for_principal_response.DescribeBudgetSpendForPrincipalResponse":
        """<p>Describes one principal's spend in each user-based budget in the account, for each budget's current period. A user-based budget uses the <code>PublicOnDemandCost</code> or <code>EstimatedContractedCost</code> metric.</p> <p>Results are paginated. Use the <code>NextToken</code> parameter to retrieve additional results.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budgets.</p>
            principal (capo_budgets.types.spend_principal.SpendPrincipal): <p>The principal whose spend you want to describe.</p>
            max_results (int, optional): <p>The maximum number of results to return in one page. Valid range is 1 to 1000. If you don't specify <code>MaxResults</code>, the default is 100.</p>
            next_token (str, optional): <p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_budget_spend_for_principal_request.DescribeBudgetSpendForPrincipalRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_budget_spend_for_principal_response.DescribeBudgetSpendForPrincipalResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_budget_spend_for_principal

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_budget_spend_for_principal.async_describe_budget_spend_for_principal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.describe_budget_spend_for_principal_request.DescribeBudgetSpendForPrincipalRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_spend_for_principal_request

            return capo_budgets.types.describe_budget_spend_for_principal_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_budgets.types.describe_budget_spend_for_principal_response.DescribeBudgetSpendForPrincipalResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_budget_spend_for_principal_response

            return capo_budgets.types.describe_budget_spend_for_principal_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeBudgetSpendForPrincipal",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_budgets.types.describe_budget_spend_for_principal_request.DescribeBudgetSpendForPrincipalRequest = {
            "account_id": account_id,
            "principal": principal,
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

    async def iter_describe_budget_spend_for_principal(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        principal: "capo_budgets.types.spend_principal.SpendPrincipal",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional[
            "capo_budgets.types.max_results_describe_budgets.MaxResultsDescribeBudgets"
        ] = None,
        next_token: Optional[
            "capo_budgets.types.spend_pagination_token.SpendPaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_budgets.types.per_budget_spend_item.PerBudgetSpendItem]":
        _token = next_token
        while True:
            _response = await self.describe_budget_spend_for_principal(
                config_overrides=config_overrides,
                account_id=account_id,
                principal=principal,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("spend_by_budget",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_notifications_for_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "capo_budgets.types.describe_notifications_for_budget_response.DescribeNotificationsForBudgetResponse":
        """<p>Lists the notifications that are associated with a budget.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose notifications you want descriptions of.</p>
            budget_name (str): <p>The name of the budget whose notifications you want descriptions of.</p>
            max_results (int, optional): <p>An optional integer that represents how many entries a paginated response contains.</p>
            next_token (str, optional): <p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_notifications_for_budget_request.DescribeNotificationsForBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_notifications_for_budget_response.DescribeNotificationsForBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_notifications_for_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_notifications_for_budget.async_describe_notifications_for_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeNotificationsForBudget")
        )
        input_: capo_budgets.types.describe_notifications_for_budget_request.DescribeNotificationsForBudgetRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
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

    async def iter_describe_notifications_for_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "AsyncIterator[capo_budgets.types.notification.Notification]":
        _token = next_token
        while True:
            _response = await self.describe_notifications_for_budget(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("notifications",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_subscribers_for_notification(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "capo_budgets.types.describe_subscribers_for_notification_response.DescribeSubscribersForNotificationResponse":
        """<p>Lists the subscribers that are associated with a notification.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose subscribers you want descriptions of.</p>
            budget_name (str): <p>The name of the budget whose subscribers you want descriptions of.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification whose subscribers you want to list.</p>
            max_results (int, optional): <p>An optional integer that represents how many entries a paginated response contains.</p>
            next_token (str, optional): <p>The pagination token that you include in your request to indicate the next set of results that you want to retrieve.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.expired_next_token_exception.ExpiredNextTokenException: <p>The pagination token expired.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_next_token_exception.InvalidNextTokenException: <p>The pagination token is invalid.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.describe_subscribers_for_notification_request.DescribeSubscribersForNotificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.describe_subscribers_for_notification_response.DescribeSubscribersForNotificationResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.describe_subscribers_for_notification

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.describe_subscribers_for_notification.async_describe_subscribers_for_notification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_budgets.types.describe_subscribers_for_notification_response.DescribeSubscribersForNotificationResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.describe_subscribers_for_notification_response

            return capo_budgets.types.describe_subscribers_for_notification_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeSubscribersForNotification", redact_output=_redact_output
            ),
        )
        input_: capo_budgets.types.describe_subscribers_for_notification_request.DescribeSubscribersForNotificationRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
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

    async def iter_describe_subscribers_for_notification(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        max_results: Optional["capo_budgets.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_budgets.types.generic_string.GenericString"] = None,
    ) -> "AsyncIterator[capo_budgets.types.subscriber.Subscriber]":
        _token = next_token
        while True:
            _response = await self.describe_subscribers_for_notification(
                config_overrides=config_overrides,
                account_id=account_id,
                budget_name=budget_name,
                notification=notification,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("subscribers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def execute_budget_action(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        execution_type: "capo_budgets.types.execution_type.ExecutionType",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> (
        "capo_budgets.types.execute_budget_action_response.ExecuteBudgetActionResponse"
    ):
        """<p> Executes a budget action. </p>

        Args:
            action_id (str): <p> A system-generated universally unique identifier (UUID) for the action. </p>
            execution_type (capo_budgets.types.execution_type.ExecutionType): <p> The type of execution. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.resource_locked_exception.ResourceLockedException: <p>The request was received and recognized by the server, but the server rejected that particular method for the requested resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.execute_budget_action_request.ExecuteBudgetActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.execute_budget_action_response.ExecuteBudgetActionResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.execute_budget_action

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.execute_budget_action.async_execute_budget_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExecuteBudgetAction")
        )
        input_: capo_budgets.types.execute_budget_action_request.ExecuteBudgetActionRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "action_id": action_id,
            "execution_type": execution_type,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_budgets.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> (
        "capo_budgets.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Lists tags associated with a budget or budget action resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_budgets.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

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
        resource_arn: "capo_budgets.types.amazon_resource_name.AmazonResourceName",
        resource_tags: "capo_budgets.types.resource_tag_list.ResourceTagList",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.tag_resource_response.TagResourceResponse":
        """<p>Creates tags for a budget or budget action resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>
            resource_tags (list[capo_budgets.types.resource_tag.ResourceTag]): <p>The tags associated with the resource.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You've reached a Service Quota limit on this resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.tag_resource

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_budgets.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_budgets.types.amazon_resource_name.AmazonResourceName",
        resource_tag_keys: "capo_budgets.types.resource_tag_key_list.ResourceTagKeyList",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.untag_resource_response.UntagResourceResponse":
        """<p>Deletes tags associated with a budget or budget action resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>
            resource_tag_keys (list[str]): <p>The key that's associated with the tag.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.untag_resource

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_budgets.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_budget(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        new_budget: "capo_budgets.types.budget.Budget",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.update_budget_response.UpdateBudgetResponse":
        """<p>Updates a budget. You can change every part of a budget except for the <code>budgetName</code> and the <code>calculatedSpend</code>. When you modify a budget, the <code>calculatedSpend</code> drops to zero until Amazon Web Services has new usage data to use for forecasting.</p> <important> <p>Only one of <code>BudgetLimit</code> or <code>PlannedBudgetLimits</code> can be present in the syntax at one time. Use the syntax that matches your case. The Request Syntax section shows the <code>BudgetLimit</code> syntax. For <code>PlannedBudgetLimits</code>, see the <a href="https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_budgets_UpdateBudget.html#API_UpdateBudget_Examples">Examples</a> section.</p> <p>Similarly, only one set of filter and metric selections can be present in the syntax at one time. Either <code>FilterExpression</code> and <code>Metrics</code> or <code>CostFilters</code> and <code>CostTypes</code>, not both or a different combination. We recommend using <code>FilterExpression</code> and <code>Metrics</code> as they provide more flexible and powerful filtering capabilities. The Request Syntax section shows the <code>FilterExpression</code>/<code>Metrics</code> syntax.</p> </important>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget that you want to update.</p>
            new_budget (capo_budgets.types.budget.Budget): <p>The budget that you want to update your budget to.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.billing_view_health_status_exception.BillingViewHealthStatusException: <p> The billing view status must be HEALTHY to perform this action. Try again when the status is HEALTHY. </p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>You've reached a Service Quota limit on this resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.update_budget_request.UpdateBudgetRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.update_budget_response.UpdateBudgetResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.update_budget

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.update_budget.async_update_budget(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.update_budget_request.UpdateBudgetRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.update_budget_request

            return capo_budgets.types.update_budget_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateBudget", redact_input=_redact_input),
        )
        input_: capo_budgets.types.update_budget_request.UpdateBudgetRequest = {
            "account_id": account_id,
            "new_budget": new_budget,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_budget_action(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        action_id: "capo_budgets.types.action_id.ActionId",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
        notification_type: Optional[
            "capo_budgets.types.notification_type.NotificationType"
        ] = None,
        action_threshold: Optional[
            "capo_budgets.types.action_threshold.ActionThreshold"
        ] = None,
        definition: Optional["capo_budgets.types.definition.Definition"] = None,
        execution_role_arn: Optional["capo_budgets.types.role_arn.RoleArn"] = None,
        approval_model: Optional[
            "capo_budgets.types.approval_model.ApprovalModel"
        ] = None,
        subscribers: Optional["capo_budgets.types.subscribers.Subscribers"] = None,
    ) -> "capo_budgets.types.update_budget_action_response.UpdateBudgetActionResponse":
        """<p> Updates a budget action. </p>

        Args:
            action_id (str): <p> A system-generated universally unique identifier (UUID) for the action. </p>
            execution_role_arn (str, optional): <p> The role passed for action execution and reversion. Roles and actions must be in the same account. </p>
            approval_model (capo_budgets.types.approval_model.ApprovalModel, optional): <p> This specifies if the action needs manual or automatic approval. </p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.resource_locked_exception.ResourceLockedException: <p>The request was received and recognized by the server, but the server rejected that particular method for the requested resource.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.update_budget_action_request.UpdateBudgetActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.update_budget_action_response.UpdateBudgetActionResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.update_budget_action

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.update_budget_action.async_update_budget_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.update_budget_action_request.UpdateBudgetActionRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.update_budget_action_request

            return capo_budgets.types.update_budget_action_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_budgets.types.update_budget_action_response.UpdateBudgetActionResponse",
        ) -> dict[str, Any]:
            import capo_budgets.types.update_budget_action_response

            return capo_budgets.types.update_budget_action_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateBudgetAction",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_budgets.types.update_budget_action_request.UpdateBudgetActionRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "action_id": action_id,
        }
        if notification_type is not None:
            input_["notification_type"] = notification_type
        if action_threshold is not None:
            input_["action_threshold"] = action_threshold
        if definition is not None:
            input_["definition"] = definition
        if execution_role_arn is not None:
            input_["execution_role_arn"] = execution_role_arn
        if approval_model is not None:
            input_["approval_model"] = approval_model
        if subscribers is not None:
            input_["subscribers"] = subscribers

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_notification(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        old_notification: "capo_budgets.types.notification.Notification",
        new_notification: "capo_budgets.types.notification.Notification",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.update_notification_response.UpdateNotificationResponse":
        """<p>Updates a notification.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose notification you want to update.</p>
            budget_name (str): <p>The name of the budget whose notification you want to update.</p>
            old_notification (capo_budgets.types.notification.Notification): <p>The previous notification that is associated with a budget.</p>
            new_notification (capo_budgets.types.notification.Notification): <p>The updated notification to be associated with a budget.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.update_notification_request.UpdateNotificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.update_notification_response.UpdateNotificationResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.update_notification

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.update_notification.async_update_notification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateNotification")
        )
        input_: capo_budgets.types.update_notification_request.UpdateNotificationRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "old_notification": old_notification,
            "new_notification": new_notification,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_subscriber(
        self,
        *,
        account_id: "capo_budgets.types.account_id.AccountId",
        budget_name: "capo_budgets.types.budget_name.BudgetName",
        notification: "capo_budgets.types.notification.Notification",
        old_subscriber: "capo_budgets.types.subscriber.Subscriber",
        new_subscriber: "capo_budgets.types.subscriber.Subscriber",
        config_overrides: Optional[AsyncBudgetsClientConfig] = None,
    ) -> "capo_budgets.types.update_subscriber_response.UpdateSubscriberResponse":
        """<p>Updates a subscriber.</p>

        Args:
            account_id (str): <p>The <code>accountId</code> that is associated with the budget whose subscriber you want to update.</p>
            budget_name (str): <p>The name of the budget whose subscriber you want to update.</p>
            notification (capo_budgets.types.notification.Notification): <p>The notification whose subscriber you want to update.</p>
            old_subscriber (capo_budgets.types.subscriber.Subscriber): <p>The previous subscriber that is associated with a budget notification.</p>
            new_subscriber (capo_budgets.types.subscriber.Subscriber): <p>The updated subscriber that is associated with a budget notification.</p>

        Raises:
            capo_budgets.errors.access_denied_exception.AccessDeniedException: <p>You are not authorized to use this operation with the given parameters.</p>
            capo_budgets.errors.duplicate_record_exception.DuplicateRecordException: <p>The budget name already exists. Budget names must be unique within an account.</p>
            capo_budgets.errors.internal_error_exception.InternalErrorException: <p>An error on the server occurred during the processing of your request. Try again later.</p>
            capo_budgets.errors.invalid_parameter_exception.InvalidParameterException: <p>An error on the client occurred. Typically, the cause is an invalid input value.</p>
            capo_budgets.errors.not_found_exception.NotFoundException: <p>We can’t locate the resource that you specified.</p>
            capo_budgets.errors.throttling_exception.ThrottlingException: <p>The number of API requests has exceeded the maximum allowed API request throttling limit for the account.</p>
            capo_budgets.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_budgets.types.update_subscriber_request.UpdateSubscriberRequest]",
        ) -> AsyncOperationResponse[
            "capo_budgets.types.update_subscriber_response.UpdateSubscriberResponse"
        ]:
            import capo_budgets._operations.aws_budget_service_gateway.update_subscriber

            (
                output,
                http_response,
            ) = await capo_budgets._operations.aws_budget_service_gateway.update_subscriber.async_update_subscriber(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_budgets.types.update_subscriber_request.UpdateSubscriberRequest",
        ) -> dict[str, Any]:
            import capo_budgets.types.update_subscriber_request

            return capo_budgets.types.update_subscriber_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateSubscriber", redact_input=_redact_input),
        )
        input_: capo_budgets.types.update_subscriber_request.UpdateSubscriberRequest = {
            "account_id": account_id,
            "budget_name": budget_name,
            "notification": notification,
            "old_subscriber": old_subscriber,
            "new_subscriber": new_subscriber,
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
