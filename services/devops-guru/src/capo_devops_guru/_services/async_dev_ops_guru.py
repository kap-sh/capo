"""Generated from Smithy shape ``com.amazonaws.devopsguru#CapstoneControlPlaneService``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_devops_guru._auth._signers
import capo_devops_guru._auth._sigv4
from capo_devops_guru._auth._identity import Credentials
from capo_devops_guru._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_devops_guru._auth._zapros_handler import AuthMiddleware
from capo_devops_guru._pagination import resolve_path as _resolve_path
from capo_devops_guru._services._aws_config import aaws_config
from capo_devops_guru._services._pipeline import (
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
    import capo_devops_guru.types.account_id_list
    import capo_devops_guru.types.add_notification_channel_request
    import capo_devops_guru.types.add_notification_channel_response
    import capo_devops_guru.types.anomaly_id
    import capo_devops_guru.types.aws_account_id
    import capo_devops_guru.types.client_token
    import capo_devops_guru.types.cost_estimation_resource_collection_filter
    import capo_devops_guru.types.delete_insight_request
    import capo_devops_guru.types.delete_insight_response
    import capo_devops_guru.types.describe_account_health_request
    import capo_devops_guru.types.describe_account_health_response
    import capo_devops_guru.types.describe_account_overview_request
    import capo_devops_guru.types.describe_account_overview_response
    import capo_devops_guru.types.describe_anomaly_request
    import capo_devops_guru.types.describe_anomaly_response
    import capo_devops_guru.types.describe_event_sources_config_request
    import capo_devops_guru.types.describe_event_sources_config_response
    import capo_devops_guru.types.describe_feedback_request
    import capo_devops_guru.types.describe_feedback_response
    import capo_devops_guru.types.describe_insight_request
    import capo_devops_guru.types.describe_insight_response
    import capo_devops_guru.types.describe_organization_health_request
    import capo_devops_guru.types.describe_organization_health_response
    import capo_devops_guru.types.describe_organization_overview_request
    import capo_devops_guru.types.describe_organization_overview_response
    import capo_devops_guru.types.describe_organization_resource_collection_health_request
    import capo_devops_guru.types.describe_organization_resource_collection_health_response
    import capo_devops_guru.types.describe_resource_collection_health_request
    import capo_devops_guru.types.describe_resource_collection_health_response
    import capo_devops_guru.types.describe_service_integration_request
    import capo_devops_guru.types.describe_service_integration_response
    import capo_devops_guru.types.event
    import capo_devops_guru.types.event_sources_config
    import capo_devops_guru.types.get_cost_estimation_request
    import capo_devops_guru.types.get_cost_estimation_response
    import capo_devops_guru.types.get_resource_collection_request
    import capo_devops_guru.types.get_resource_collection_response
    import capo_devops_guru.types.insight_feedback
    import capo_devops_guru.types.insight_id
    import capo_devops_guru.types.insight_type
    import capo_devops_guru.types.list_anomalies_for_insight_filters
    import capo_devops_guru.types.list_anomalies_for_insight_max_results
    import capo_devops_guru.types.list_anomalies_for_insight_request
    import capo_devops_guru.types.list_anomalies_for_insight_response
    import capo_devops_guru.types.list_anomalous_log_groups_max_results
    import capo_devops_guru.types.list_anomalous_log_groups_request
    import capo_devops_guru.types.list_anomalous_log_groups_response
    import capo_devops_guru.types.list_events_filters
    import capo_devops_guru.types.list_events_max_results
    import capo_devops_guru.types.list_events_request
    import capo_devops_guru.types.list_events_response
    import capo_devops_guru.types.list_insights_account_id_list
    import capo_devops_guru.types.list_insights_max_results
    import capo_devops_guru.types.list_insights_organizational_unit_id_list
    import capo_devops_guru.types.list_insights_request
    import capo_devops_guru.types.list_insights_response
    import capo_devops_guru.types.list_insights_status_filter
    import capo_devops_guru.types.list_monitored_resources_filters
    import capo_devops_guru.types.list_monitored_resources_max_results
    import capo_devops_guru.types.list_monitored_resources_request
    import capo_devops_guru.types.list_monitored_resources_response
    import capo_devops_guru.types.list_notification_channels_request
    import capo_devops_guru.types.list_notification_channels_response
    import capo_devops_guru.types.list_organization_insights_request
    import capo_devops_guru.types.list_organization_insights_response
    import capo_devops_guru.types.list_recommendations_request
    import capo_devops_guru.types.list_recommendations_response
    import capo_devops_guru.types.locale
    import capo_devops_guru.types.notification_channel
    import capo_devops_guru.types.notification_channel_config
    import capo_devops_guru.types.notification_channel_id
    import capo_devops_guru.types.organization_resource_collection_max_results
    import capo_devops_guru.types.organization_resource_collection_type
    import capo_devops_guru.types.organizational_unit_id_list
    import capo_devops_guru.types.put_feedback_request
    import capo_devops_guru.types.put_feedback_response
    import capo_devops_guru.types.recommendation
    import capo_devops_guru.types.remove_notification_channel_request
    import capo_devops_guru.types.remove_notification_channel_response
    import capo_devops_guru.types.resource_collection_type
    import capo_devops_guru.types.search_insights_account_id_list
    import capo_devops_guru.types.search_insights_filters
    import capo_devops_guru.types.search_insights_max_results
    import capo_devops_guru.types.search_insights_request
    import capo_devops_guru.types.search_insights_response
    import capo_devops_guru.types.search_organization_insights_filters
    import capo_devops_guru.types.search_organization_insights_max_results
    import capo_devops_guru.types.search_organization_insights_request
    import capo_devops_guru.types.search_organization_insights_response
    import capo_devops_guru.types.start_cost_estimation_request
    import capo_devops_guru.types.start_cost_estimation_response
    import capo_devops_guru.types.start_time_range
    import capo_devops_guru.types.timestamp
    import capo_devops_guru.types.update_event_sources_config_request
    import capo_devops_guru.types.update_event_sources_config_response
    import capo_devops_guru.types.update_resource_collection_action
    import capo_devops_guru.types.update_resource_collection_filter
    import capo_devops_guru.types.update_resource_collection_request
    import capo_devops_guru.types.update_resource_collection_response
    import capo_devops_guru.types.update_service_integration_config
    import capo_devops_guru.types.update_service_integration_request
    import capo_devops_guru.types.update_service_integration_response
    import capo_devops_guru.types.uuid_next_token


class AsyncDevOpsGuruClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncDevOpsGuruClient:
    """A client for the ``DevOpsGuru`` service.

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
        self._config = AsyncDevOpsGuruClientConfig(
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
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncDevOpsGuruClientConfig = config_overrides or {}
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

    async def add_notification_channel(
        self,
        *,
        config: "capo_devops_guru.types.notification_channel_config.NotificationChannelConfig",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
    ) -> "capo_devops_guru.types.add_notification_channel_response.AddNotificationChannelResponse":
        """<p> Adds a notification channel to DevOps Guru. A notification channel is used to notify you about important DevOps Guru events, such as when an insight is generated. </p> <p>If you use an Amazon SNS topic in another account, you must attach a policy to it that grants DevOps Guru permission to send it notifications. DevOps Guru adds the required policy on your behalf to send notifications using Amazon SNS in your account. DevOps Guru only supports standard SNS topics. For more information, see <a href="https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-required-permissions.html">Permissions for Amazon SNS topics</a>.</p> <p>If you use an Amazon SNS topic that is encrypted by an Amazon Web Services Key Management Service customer-managed key (CMK), then you must add permissions to the CMK. For more information, see <a href="https://docs.aws.amazon.com/devops-guru/latest/userguide/sns-kms-permissions.html">Permissions for Amazon Web Services KMS–encrypted Amazon SNS topics</a>.</p>

        Args:
            config (capo_devops_guru.types.notification_channel_config.NotificationChannelConfig): <p> A <code>NotificationChannelConfig</code> object that specifies what type of notification channel to add. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS). </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request contains a value that exceeds a maximum quota.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.add_notification_channel_request.AddNotificationChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.add_notification_channel_response.AddNotificationChannelResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.add_notification_channel

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.add_notification_channel.async_add_notification_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddNotificationChannel")
        )
        input_: capo_devops_guru.types.add_notification_channel_request.AddNotificationChannelRequest = {
            "config": config
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_insight(
        self,
        *,
        id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
    ) -> "capo_devops_guru.types.delete_insight_response.DeleteInsightResponse":
        """<p>Deletes the insight along with the associated anomalies, events and recommendations.</p>

        Args:
            id (str): <p>The ID of the insight.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.delete_insight_request.DeleteInsightRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.delete_insight_response.DeleteInsightResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.delete_insight

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.delete_insight.async_delete_insight(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInsight")
        )
        input_: capo_devops_guru.types.delete_insight_request.DeleteInsightRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_account_health(
        self, *, config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None
    ) -> "capo_devops_guru.types.describe_account_health_response.DescribeAccountHealthResponse":
        """<p> Returns the number of open reactive insights, the number of open proactive insights, and the number of metrics analyzed in your Amazon Web Services account. Use these numbers to gauge the health of operations in your Amazon Web Services account. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_account_health_request.DescribeAccountHealthRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_account_health_response.DescribeAccountHealthResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_account_health

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_account_health.async_describe_account_health(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAccountHealth")
        )
        input_: capo_devops_guru.types.describe_account_health_request.DescribeAccountHealthRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_account_overview(
        self,
        *,
        from_time: "capo_devops_guru.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        to_time: Optional["capo_devops_guru.types.timestamp.Timestamp"] = None,
    ) -> "capo_devops_guru.types.describe_account_overview_response.DescribeAccountOverviewResponse":
        """<p> For the time range passed in, returns the number of open reactive insight that were created, the number of open proactive insights that were created, and the Mean Time to Recover (MTTR) for all closed reactive insights. </p>

        Args:
            from_time (datetime.datetime): <p> The start of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred after this day. </p>
            to_time (datetime.datetime, optional): <p> The end of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred before this day. If this is not specified, then the current day is used. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_account_overview_request.DescribeAccountOverviewRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_account_overview_response.DescribeAccountOverviewResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_account_overview

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_account_overview.async_describe_account_overview(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAccountOverview")
        )
        input_: capo_devops_guru.types.describe_account_overview_request.DescribeAccountOverviewRequest = {
            "from_time": from_time
        }
        if to_time is not None:
            input_["to_time"] = to_time

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_anomaly(
        self,
        *,
        id: "capo_devops_guru.types.anomaly_id.AnomalyId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "capo_devops_guru.types.describe_anomaly_response.DescribeAnomalyResponse":
        """<p> Returns details about an anomaly that you specify using its ID. </p>

        Args:
            id (str): <p> The ID of the anomaly. </p>
            account_id (str, optional): <p>The ID of the member account.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_anomaly_request.DescribeAnomalyRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_anomaly_response.DescribeAnomalyResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_anomaly

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_anomaly.async_describe_anomaly(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAnomaly")
        )
        input_: capo_devops_guru.types.describe_anomaly_request.DescribeAnomalyRequest = {
            "id": id
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_event_sources_config(
        self, *, config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None
    ) -> "capo_devops_guru.types.describe_event_sources_config_response.DescribeEventSourcesConfigResponse":
        """<p>Returns the integration status of services that are integrated with DevOps Guru as Consumer via EventBridge. The one service that can be integrated with DevOps Guru is Amazon CodeGuru Profiler, which can produce proactive recommendations which can be stored and viewed in DevOps Guru.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_event_sources_config_request.DescribeEventSourcesConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_event_sources_config_response.DescribeEventSourcesConfigResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_event_sources_config

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_event_sources_config.async_describe_event_sources_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEventSourcesConfig")
        )
        input_: capo_devops_guru.types.describe_event_sources_config_request.DescribeEventSourcesConfigRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_feedback(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        insight_id: Optional["capo_devops_guru.types.insight_id.InsightId"] = None,
    ) -> "capo_devops_guru.types.describe_feedback_response.DescribeFeedbackResponse":
        """<p> Returns the most recent feedback submitted in the current Amazon Web Services account and Region. </p>

        Args:
            insight_id (str, optional): <p> The ID of the insight for which the feedback was provided. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_feedback_request.DescribeFeedbackRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_feedback_response.DescribeFeedbackResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_feedback

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_feedback.async_describe_feedback(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeFeedback")
        )
        input_: capo_devops_guru.types.describe_feedback_request.DescribeFeedbackRequest = {}
        if insight_id is not None:
            input_["insight_id"] = insight_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_insight(
        self,
        *,
        id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "capo_devops_guru.types.describe_insight_response.DescribeInsightResponse":
        """<p> Returns details about an insight that you specify using its ID. </p>

        Args:
            id (str): <p> The ID of the insight. </p>
            account_id (str, optional): <p>The ID of the member account in the organization.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_insight_request.DescribeInsightRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_insight_response.DescribeInsightResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_insight

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_insight.async_describe_insight(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeInsight")
        )
        input_: capo_devops_guru.types.describe_insight_request.DescribeInsightRequest = {
            "id": id
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_organization_health(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        account_ids: Optional[
            "capo_devops_guru.types.account_id_list.AccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.organizational_unit_id_list.OrganizationalUnitIdList"
        ] = None,
    ) -> "capo_devops_guru.types.describe_organization_health_response.DescribeOrganizationHealthResponse":
        """<p>Returns active insights, predictive insights, and resource hours analyzed in last hour.</p>

        Args:
            account_ids (list[str], optional): <p>The ID of the Amazon Web Services account.</p>
            organizational_unit_ids (list[str], optional): <p>The ID of the organizational unit.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_organization_health_request.DescribeOrganizationHealthRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_organization_health_response.DescribeOrganizationHealthResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_organization_health

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_organization_health.async_describe_organization_health(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeOrganizationHealth")
        )
        input_: capo_devops_guru.types.describe_organization_health_request.DescribeOrganizationHealthRequest = {}
        if account_ids is not None:
            input_["account_ids"] = account_ids
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_organization_overview(
        self,
        *,
        from_time: "capo_devops_guru.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        to_time: Optional["capo_devops_guru.types.timestamp.Timestamp"] = None,
        account_ids: Optional[
            "capo_devops_guru.types.account_id_list.AccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.organizational_unit_id_list.OrganizationalUnitIdList"
        ] = None,
    ) -> "capo_devops_guru.types.describe_organization_overview_response.DescribeOrganizationOverviewResponse":
        """<p>Returns an overview of your organization's history based on the specified time range. The overview includes the total reactive and proactive insights.</p>

        Args:
            from_time (datetime.datetime): <p> The start of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred after this day. </p>
            to_time (datetime.datetime, optional): <p> The end of the time range passed in. The start time granularity is at the day level. The floor of the start time is used. Returned information occurred before this day. If this is not specified, then the current day is used. </p>
            account_ids (list[str], optional): <p>The ID of the Amazon Web Services account.</p>
            organizational_unit_ids (list[str], optional): <p>The ID of the organizational unit.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_organization_overview_request.DescribeOrganizationOverviewRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_organization_overview_response.DescribeOrganizationOverviewResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_organization_overview

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_organization_overview.async_describe_organization_overview(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeOrganizationOverview")
        )
        input_: capo_devops_guru.types.describe_organization_overview_request.DescribeOrganizationOverviewRequest = {
            "from_time": from_time
        }
        if to_time is not None:
            input_["to_time"] = to_time
        if account_ids is not None:
            input_["account_ids"] = account_ids
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_organization_resource_collection_health(
        self,
        *,
        organization_resource_collection_type: "capo_devops_guru.types.organization_resource_collection_type.OrganizationResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        account_ids: Optional[
            "capo_devops_guru.types.account_id_list.AccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.organizational_unit_id_list.OrganizationalUnitIdList"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.organization_resource_collection_max_results.OrganizationResourceCollectionMaxResults"
        ] = None,
    ) -> "capo_devops_guru.types.describe_organization_resource_collection_health_response.DescribeOrganizationResourceCollectionHealthResponse":
        """<p>Provides an overview of your system's health. If additional member accounts are part of your organization, you can filter those accounts using the <code>AccountIds</code> field.</p>

        Args:
            organization_resource_collection_type (capo_devops_guru.types.organization_resource_collection_type.OrganizationResourceCollectionType): <p> An Amazon Web Services resource collection type. This type specifies how analyzed Amazon Web Services resources are defined. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>
            account_ids (list[str], optional): <p>The ID of the Amazon Web Services account.</p>
            organizational_unit_ids (list[str], optional): <p>The ID of the organizational unit.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_organization_resource_collection_health_request.DescribeOrganizationResourceCollectionHealthRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_organization_resource_collection_health_response.DescribeOrganizationResourceCollectionHealthResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_organization_resource_collection_health

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_organization_resource_collection_health.async_describe_organization_resource_collection_health(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeOrganizationResourceCollectionHealth"),
        )
        input_: capo_devops_guru.types.describe_organization_resource_collection_health_request.DescribeOrganizationResourceCollectionHealthRequest = {
            "organization_resource_collection_type": organization_resource_collection_type
        }
        if account_ids is not None:
            input_["account_ids"] = account_ids
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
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

    async def iter_describe_organization_resource_collection_health(
        self,
        *,
        organization_resource_collection_type: "capo_devops_guru.types.organization_resource_collection_type.OrganizationResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        account_ids: Optional[
            "capo_devops_guru.types.account_id_list.AccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.organizational_unit_id_list.OrganizationalUnitIdList"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.organization_resource_collection_max_results.OrganizationResourceCollectionMaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.describe_organization_resource_collection_health_response.DescribeOrganizationResourceCollectionHealthResponse]":
        _token = next_token
        while True:
            _response = await self.describe_organization_resource_collection_health(
                config_overrides=config_overrides,
                organization_resource_collection_type=organization_resource_collection_type,
                account_ids=account_ids,
                organizational_unit_ids=organizational_unit_ids,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_resource_collection_health(
        self,
        *,
        resource_collection_type: "capo_devops_guru.types.resource_collection_type.ResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.describe_resource_collection_health_response.DescribeResourceCollectionHealthResponse":
        """<p> Returns the number of open proactive insights, open reactive insights, and the Mean Time to Recover (MTTR) for all closed insights in resource collections in your account. You specify the type of Amazon Web Services resources collection. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>

        Args:
            resource_collection_type (capo_devops_guru.types.resource_collection_type.ResourceCollectionType): <p> An Amazon Web Services resource collection type. This type specifies how analyzed Amazon Web Services resources are defined. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_resource_collection_health_request.DescribeResourceCollectionHealthRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_resource_collection_health_response.DescribeResourceCollectionHealthResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_resource_collection_health

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_resource_collection_health.async_describe_resource_collection_health(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeResourceCollectionHealth")
        )
        input_: capo_devops_guru.types.describe_resource_collection_health_request.DescribeResourceCollectionHealthRequest = {
            "resource_collection_type": resource_collection_type
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_resource_collection_health(
        self,
        *,
        resource_collection_type: "capo_devops_guru.types.resource_collection_type.ResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.describe_resource_collection_health_response.DescribeResourceCollectionHealthResponse]":
        _token = next_token
        while True:
            _response = await self.describe_resource_collection_health(
                config_overrides=config_overrides,
                resource_collection_type=resource_collection_type,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_service_integration(
        self, *, config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None
    ) -> "capo_devops_guru.types.describe_service_integration_response.DescribeServiceIntegrationResponse":
        """<p> Returns the integration status of services that are integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon Web Services Systems Manager, which can be used to create an OpsItem for each generated insight. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.describe_service_integration_request.DescribeServiceIntegrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.describe_service_integration_response.DescribeServiceIntegrationResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.describe_service_integration

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.describe_service_integration.async_describe_service_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeServiceIntegration")
        )
        input_: capo_devops_guru.types.describe_service_integration_request.DescribeServiceIntegrationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_cost_estimation(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> (
        "capo_devops_guru.types.get_cost_estimation_response.GetCostEstimationResponse"
    ):
        """<p>Returns an estimate of the monthly cost for DevOps Guru to analyze your Amazon Web Services resources. For more information, see <a href="https://docs.aws.amazon.com/devops-guru/latest/userguide/cost-estimate.html">Estimate your Amazon DevOps Guru costs</a> and <a href="http://aws.amazon.com/devops-guru/pricing/">Amazon DevOps Guru pricing</a>.</p>

        Args:
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.get_cost_estimation_request.GetCostEstimationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.get_cost_estimation_response.GetCostEstimationResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.get_cost_estimation

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.get_cost_estimation.async_get_cost_estimation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCostEstimation")
        )
        input_: capo_devops_guru.types.get_cost_estimation_request.GetCostEstimationRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_cost_estimation(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.get_cost_estimation_response.GetCostEstimationResponse]":
        _token = next_token
        while True:
            _response = await self.get_cost_estimation(
                config_overrides=config_overrides,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_resource_collection(
        self,
        *,
        resource_collection_type: "capo_devops_guru.types.resource_collection_type.ResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.get_resource_collection_response.GetResourceCollectionResponse":
        """<p> Returns lists Amazon Web Services resources that are of the specified resource collection type. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. </p>

        Args:
            resource_collection_type (capo_devops_guru.types.resource_collection_type.ResourceCollectionType): <p> The type of Amazon Web Services resource collections to return. The one valid value is <code>CLOUD_FORMATION</code> for Amazon Web Services CloudFormation stacks. </p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.get_resource_collection_request.GetResourceCollectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.get_resource_collection_response.GetResourceCollectionResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.get_resource_collection

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.get_resource_collection.async_get_resource_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourceCollection")
        )
        input_: capo_devops_guru.types.get_resource_collection_request.GetResourceCollectionRequest = {
            "resource_collection_type": resource_collection_type
        }
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_resource_collection(
        self,
        *,
        resource_collection_type: "capo_devops_guru.types.resource_collection_type.ResourceCollectionType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.get_resource_collection_response.GetResourceCollectionResponse]":
        _token = next_token
        while True:
            _response = await self.get_resource_collection(
                config_overrides=config_overrides,
                resource_collection_type=resource_collection_type,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_anomalies_for_insight(
        self,
        *,
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        start_time_range: Optional[
            "capo_devops_guru.types.start_time_range.StartTimeRange"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_anomalies_for_insight_max_results.ListAnomaliesForInsightMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
        filters: Optional[
            "capo_devops_guru.types.list_anomalies_for_insight_filters.ListAnomaliesForInsightFilters"
        ] = None,
    ) -> "capo_devops_guru.types.list_anomalies_for_insight_response.ListAnomaliesForInsightResponse":
        """<p> Returns a list of the anomalies that belong to an insight that you specify using its ID. </p>

        Args:
            insight_id (str): <p> The ID of the insight. The returned anomalies belong to this insight. </p>
            start_time_range (capo_devops_guru.types.start_time_range.StartTimeRange, optional): <p> A time range used to specify when the requested anomalies started. All returned anomalies started during this time range. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            account_id (str, optional): <p>The ID of the Amazon Web Services account. </p>
            filters (capo_devops_guru.types.list_anomalies_for_insight_filters.ListAnomaliesForInsightFilters, optional): <p> Specifies one or more service names that are used to list anomalies. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_anomalies_for_insight_request.ListAnomaliesForInsightRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_anomalies_for_insight_response.ListAnomaliesForInsightResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_anomalies_for_insight

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_anomalies_for_insight.async_list_anomalies_for_insight(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAnomaliesForInsight")
        )
        input_: capo_devops_guru.types.list_anomalies_for_insight_request.ListAnomaliesForInsightRequest = {
            "insight_id": insight_id
        }
        if start_time_range is not None:
            input_["start_time_range"] = start_time_range
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if account_id is not None:
            input_["account_id"] = account_id
        if filters is not None:
            input_["filters"] = filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_anomalies_for_insight(
        self,
        *,
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        start_time_range: Optional[
            "capo_devops_guru.types.start_time_range.StartTimeRange"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_anomalies_for_insight_max_results.ListAnomaliesForInsightMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
        filters: Optional[
            "capo_devops_guru.types.list_anomalies_for_insight_filters.ListAnomaliesForInsightFilters"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.list_anomalies_for_insight_response.ListAnomaliesForInsightResponse]":
        _token = next_token
        while True:
            _response = await self.list_anomalies_for_insight(
                config_overrides=config_overrides,
                insight_id=insight_id,
                start_time_range=start_time_range,
                max_results=max_results,
                next_token=_token,
                account_id=account_id,
                filters=filters,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_anomalous_log_groups(
        self,
        *,
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_anomalous_log_groups_max_results.ListAnomalousLogGroupsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.list_anomalous_log_groups_response.ListAnomalousLogGroupsResponse":
        """<p> Returns the list of log groups that contain log anomalies. </p>

        Args:
            insight_id (str): <p> The ID of the insight containing the log groups. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_anomalous_log_groups_request.ListAnomalousLogGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_anomalous_log_groups_response.ListAnomalousLogGroupsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_anomalous_log_groups

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_anomalous_log_groups.async_list_anomalous_log_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAnomalousLogGroups")
        )
        input_: capo_devops_guru.types.list_anomalous_log_groups_request.ListAnomalousLogGroupsRequest = {
            "insight_id": insight_id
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

    async def iter_list_anomalous_log_groups(
        self,
        *,
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_anomalous_log_groups_max_results.ListAnomalousLogGroupsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.list_anomalous_log_groups_response.ListAnomalousLogGroupsResponse]":
        _token = next_token
        while True:
            _response = await self.list_anomalous_log_groups(
                config_overrides=config_overrides,
                insight_id=insight_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_events(
        self,
        *,
        filters: "capo_devops_guru.types.list_events_filters.ListEventsFilters",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_events_max_results.ListEventsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "capo_devops_guru.types.list_events_response.ListEventsResponse":
        """<p> Returns a list of the events emitted by the resources that are evaluated by DevOps Guru. You can use filters to specify which events are returned. </p>

        Args:
            filters (capo_devops_guru.types.list_events_filters.ListEventsFilters): <p> A <code>ListEventsFilters</code> object used to specify which events to return. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            account_id (str, optional): <p>The ID of the Amazon Web Services account. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_events_request.ListEventsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_events_response.ListEventsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_events

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_events.async_list_events(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEvents")
        )
        input_: capo_devops_guru.types.list_events_request.ListEventsRequest = {
            "filters": filters
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_events(
        self,
        *,
        filters: "capo_devops_guru.types.list_events_filters.ListEventsFilters",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_events_max_results.ListEventsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.event.Event]":
        _token = next_token
        while True:
            _response = await self.list_events(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
                account_id=account_id,
            )
            _page = _resolve_path(_response, ("events",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_insights(
        self,
        *,
        status_filter: "capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_insights_max_results.ListInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.list_insights_response.ListInsightsResponse":
        """<p> Returns a list of insights in your Amazon Web Services account. You can specify which insights are returned by their start time and status (<code>ONGOING</code>, <code>CLOSED</code>, or <code>ANY</code>). </p>

        Args:
            status_filter (capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter): <p> A filter used to filter the returned insights by their status. You can specify one status filter. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_insights_request.ListInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_insights_response.ListInsightsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_insights

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_insights.async_list_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInsights")
        )
        input_: capo_devops_guru.types.list_insights_request.ListInsightsRequest = {
            "status_filter": status_filter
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

    async def iter_list_insights(
        self,
        *,
        status_filter: "capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_insights_max_results.ListInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.list_insights_response.ListInsightsResponse]":
        _token = next_token
        while True:
            _response = await self.list_insights(
                config_overrides=config_overrides,
                status_filter=status_filter,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_monitored_resources(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.list_monitored_resources_filters.ListMonitoredResourcesFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_monitored_resources_max_results.ListMonitoredResourcesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.list_monitored_resources_response.ListMonitoredResourcesResponse":
        """<p> Returns the list of all log groups that are being monitored and tagged by DevOps Guru. </p>

        Args:
            filters (capo_devops_guru.types.list_monitored_resources_filters.ListMonitoredResourcesFilters, optional): <p> Filters to determine which monitored resources you want to retrieve. You can filter by resource type or resource permission status. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_monitored_resources_request.ListMonitoredResourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_monitored_resources_response.ListMonitoredResourcesResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_monitored_resources

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_monitored_resources.async_list_monitored_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListMonitoredResources")
        )
        input_: capo_devops_guru.types.list_monitored_resources_request.ListMonitoredResourcesRequest = {}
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

    async def iter_list_monitored_resources(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.list_monitored_resources_filters.ListMonitoredResourcesFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_monitored_resources_max_results.ListMonitoredResourcesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.list_monitored_resources_response.ListMonitoredResourcesResponse]":
        _token = next_token
        while True:
            _response = await self.list_monitored_resources(
                config_overrides=config_overrides,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_notification_channels(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.list_notification_channels_response.ListNotificationChannelsResponse":
        """<p> Returns a list of notification channels configured for DevOps Guru. Each notification channel is used to notify you when DevOps Guru generates an insight that contains information about how to improve your operations. The one supported notification channel is Amazon Simple Notification Service (Amazon SNS). </p>

        Args:
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_notification_channels_request.ListNotificationChannelsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_notification_channels_response.ListNotificationChannelsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_notification_channels

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_notification_channels.async_list_notification_channels(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNotificationChannels")
        )
        input_: capo_devops_guru.types.list_notification_channels_request.ListNotificationChannelsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_notification_channels(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> (
        "AsyncIterator[capo_devops_guru.types.notification_channel.NotificationChannel]"
    ):
        _token = next_token
        while True:
            _response = await self.list_notification_channels(
                config_overrides=config_overrides,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("channels",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_organization_insights(
        self,
        *,
        status_filter: "capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_insights_max_results.ListInsightsMaxResults"
        ] = None,
        account_ids: Optional[
            "capo_devops_guru.types.list_insights_account_id_list.ListInsightsAccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.list_insights_organizational_unit_id_list.ListInsightsOrganizationalUnitIdList"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.list_organization_insights_response.ListOrganizationInsightsResponse":
        """<p>Returns a list of insights associated with the account or OU Id.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            account_ids (list[str], optional): <p>The ID of the Amazon Web Services account. </p>
            organizational_unit_ids (list[str], optional): <p>The ID of the organizational unit.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_organization_insights_request.ListOrganizationInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_organization_insights_response.ListOrganizationInsightsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_organization_insights

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_organization_insights.async_list_organization_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOrganizationInsights")
        )
        input_: capo_devops_guru.types.list_organization_insights_request.ListOrganizationInsightsRequest = {
            "status_filter": status_filter
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if account_ids is not None:
            input_["account_ids"] = account_ids
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_organization_insights(
        self,
        *,
        status_filter: "capo_devops_guru.types.list_insights_status_filter.ListInsightsStatusFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        max_results: Optional[
            "capo_devops_guru.types.list_insights_max_results.ListInsightsMaxResults"
        ] = None,
        account_ids: Optional[
            "capo_devops_guru.types.list_insights_account_id_list.ListInsightsAccountIdList"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_devops_guru.types.list_insights_organizational_unit_id_list.ListInsightsOrganizationalUnitIdList"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.list_organization_insights_response.ListOrganizationInsightsResponse]":
        _token = next_token
        while True:
            _response = await self.list_organization_insights(
                config_overrides=config_overrides,
                status_filter=status_filter,
                max_results=max_results,
                account_ids=account_ids,
                organizational_unit_ids=organizational_unit_ids,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_recommendations(
        self,
        *,
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        locale: Optional["capo_devops_guru.types.locale.Locale"] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "capo_devops_guru.types.list_recommendations_response.ListRecommendationsResponse":
        """<p> Returns a list of a specified insight's recommendations. Each recommendation includes a list of related metrics and a list of related events. </p>

        Args:
            insight_id (str): <p> The ID of the requested insight. </p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            locale (capo_devops_guru.types.locale.Locale, optional): <p>A locale that specifies the language to use for recommendations.</p>
            account_id (str, optional): <p>The ID of the Amazon Web Services account. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.list_recommendations_request.ListRecommendationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.list_recommendations_response.ListRecommendationsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.list_recommendations

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.list_recommendations.async_list_recommendations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendations")
        )
        input_: capo_devops_guru.types.list_recommendations_request.ListRecommendationsRequest = {
            "insight_id": insight_id
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if locale is not None:
            input_["locale"] = locale
        if account_id is not None:
            input_["account_id"] = account_id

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
        insight_id: "capo_devops_guru.types.insight_id.InsightId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
        locale: Optional["capo_devops_guru.types.locale.Locale"] = None,
        account_id: Optional[
            "capo_devops_guru.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.recommendation.Recommendation]":
        _token = next_token
        while True:
            _response = await self.list_recommendations(
                config_overrides=config_overrides,
                insight_id=insight_id,
                next_token=_token,
                locale=locale,
                account_id=account_id,
            )
            _page = _resolve_path(_response, ("recommendations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_feedback(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        insight_feedback: Optional[
            "capo_devops_guru.types.insight_feedback.InsightFeedback"
        ] = None,
    ) -> "capo_devops_guru.types.put_feedback_response.PutFeedbackResponse":
        """<p> Collects customer feedback about the specified insight. </p>

        Args:
            insight_feedback (capo_devops_guru.types.insight_feedback.InsightFeedback, optional): <p> The feedback from customers is about the recommendations in this insight. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.put_feedback_request.PutFeedbackRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.put_feedback_response.PutFeedbackResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.put_feedback

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.put_feedback.async_put_feedback(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutFeedback")
        )
        input_: capo_devops_guru.types.put_feedback_request.PutFeedbackRequest = {}
        if insight_feedback is not None:
            input_["insight_feedback"] = insight_feedback

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_notification_channel(
        self,
        *,
        id: "capo_devops_guru.types.notification_channel_id.NotificationChannelId",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
    ) -> "capo_devops_guru.types.remove_notification_channel_response.RemoveNotificationChannelResponse":
        """<p> Removes a notification channel from DevOps Guru. A notification channel is used to notify you when DevOps Guru generates an insight that contains information about how to improve your operations. </p>

        Args:
            id (str): <p> The ID of the notification channel to be removed. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.remove_notification_channel_request.RemoveNotificationChannelRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.remove_notification_channel_response.RemoveNotificationChannelResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.remove_notification_channel

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.remove_notification_channel.async_remove_notification_channel(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveNotificationChannel")
        )
        input_: capo_devops_guru.types.remove_notification_channel_request.RemoveNotificationChannelRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def search_insights(
        self,
        *,
        start_time_range: "capo_devops_guru.types.start_time_range.StartTimeRange",
        type: "capo_devops_guru.types.insight_type.InsightType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.search_insights_filters.SearchInsightsFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.search_insights_max_results.SearchInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.search_insights_response.SearchInsightsResponse":
        """<p> Returns a list of insights in your Amazon Web Services account. You can specify which insights are returned by their start time, one or more statuses (<code>ONGOING</code> or <code>CLOSED</code>), one or more severities (<code>LOW</code>, <code>MEDIUM</code>, and <code>HIGH</code>), and type (<code>REACTIVE</code> or <code>PROACTIVE</code>). </p> <p> Use the <code>Filters</code> parameter to specify status and severity search parameters. Use the <code>Type</code> parameter to specify <code>REACTIVE</code> or <code>PROACTIVE</code> in your search. </p>

        Args:
            start_time_range (capo_devops_guru.types.start_time_range.StartTimeRange): <p> The start of the time range passed in. Returned insights occurred after this time. </p>
            filters (capo_devops_guru.types.search_insights_filters.SearchInsightsFilters, optional): <p> A <code>SearchInsightsFilters</code> object that is used to set the severity and status filters on your insight search. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            type (capo_devops_guru.types.insight_type.InsightType): <p> The type of insights you are searching for (<code>REACTIVE</code> or <code>PROACTIVE</code>). </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.search_insights_request.SearchInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.search_insights_response.SearchInsightsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.search_insights

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.search_insights.async_search_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchInsights")
        )
        input_: capo_devops_guru.types.search_insights_request.SearchInsightsRequest = {
            "start_time_range": start_time_range,
            "type": type,
        }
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

    async def iter_search_insights(
        self,
        *,
        start_time_range: "capo_devops_guru.types.start_time_range.StartTimeRange",
        type: "capo_devops_guru.types.insight_type.InsightType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.search_insights_filters.SearchInsightsFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.search_insights_max_results.SearchInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.search_insights_response.SearchInsightsResponse]":
        _token = next_token
        while True:
            _response = await self.search_insights(
                config_overrides=config_overrides,
                start_time_range=start_time_range,
                filters=filters,
                max_results=max_results,
                next_token=_token,
                type=type,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def search_organization_insights(
        self,
        *,
        account_ids: "capo_devops_guru.types.search_insights_account_id_list.SearchInsightsAccountIdList",
        start_time_range: "capo_devops_guru.types.start_time_range.StartTimeRange",
        type: "capo_devops_guru.types.insight_type.InsightType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.search_organization_insights_filters.SearchOrganizationInsightsFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.search_organization_insights_max_results.SearchOrganizationInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "capo_devops_guru.types.search_organization_insights_response.SearchOrganizationInsightsResponse":
        """<p> Returns a list of insights in your organization. You can specify which insights are returned by their start time, one or more statuses (<code>ONGOING</code>, <code>CLOSED</code>, and <code>CLOSED</code>), one or more severities (<code>LOW</code>, <code>MEDIUM</code>, and <code>HIGH</code>), and type (<code>REACTIVE</code> or <code>PROACTIVE</code>). </p> <p> Use the <code>Filters</code> parameter to specify status and severity search parameters. Use the <code>Type</code> parameter to specify <code>REACTIVE</code> or <code>PROACTIVE</code> in your search. </p>

        Args:
            account_ids (list[str]): <p>The ID of the Amazon Web Services account. </p>
            filters (capo_devops_guru.types.search_organization_insights_filters.SearchOrganizationInsightsFilters, optional): <p> A <code>SearchOrganizationInsightsFilters</code> object that is used to set the severity and status filters on your insight search. </p>
            max_results (int, optional): <p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            type (capo_devops_guru.types.insight_type.InsightType): <p> The type of insights you are searching for (<code>REACTIVE</code> or <code>PROACTIVE</code>). </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.search_organization_insights_request.SearchOrganizationInsightsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.search_organization_insights_response.SearchOrganizationInsightsResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.search_organization_insights

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.search_organization_insights.async_search_organization_insights(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SearchOrganizationInsights")
        )
        input_: capo_devops_guru.types.search_organization_insights_request.SearchOrganizationInsightsRequest = {
            "account_ids": account_ids,
            "start_time_range": start_time_range,
            "type": type,
        }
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

    async def iter_search_organization_insights(
        self,
        *,
        account_ids: "capo_devops_guru.types.search_insights_account_id_list.SearchInsightsAccountIdList",
        start_time_range: "capo_devops_guru.types.start_time_range.StartTimeRange",
        type: "capo_devops_guru.types.insight_type.InsightType",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        filters: Optional[
            "capo_devops_guru.types.search_organization_insights_filters.SearchOrganizationInsightsFilters"
        ] = None,
        max_results: Optional[
            "capo_devops_guru.types.search_organization_insights_max_results.SearchOrganizationInsightsMaxResults"
        ] = None,
        next_token: Optional[
            "capo_devops_guru.types.uuid_next_token.UuidNextToken"
        ] = None,
    ) -> "AsyncIterator[capo_devops_guru.types.search_organization_insights_response.SearchOrganizationInsightsResponse]":
        _token = next_token
        while True:
            _response = await self.search_organization_insights(
                config_overrides=config_overrides,
                account_ids=account_ids,
                start_time_range=start_time_range,
                filters=filters,
                max_results=max_results,
                next_token=_token,
                type=type,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_cost_estimation(
        self,
        *,
        resource_collection: "capo_devops_guru.types.cost_estimation_resource_collection_filter.CostEstimationResourceCollectionFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        client_token: Optional[
            "capo_devops_guru.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_devops_guru.types.start_cost_estimation_response.StartCostEstimationResponse":
        """<p>Starts the creation of an estimate of the monthly cost to analyze your Amazon Web Services resources.</p>

        Args:
            resource_collection (capo_devops_guru.types.cost_estimation_resource_collection_filter.CostEstimationResourceCollectionFilter): <p>The collection of Amazon Web Services resources used to create a monthly DevOps Guru cost estimate.</p>
            client_token (str, optional): <p>The idempotency token used to identify each cost estimate request.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.resource_not_found_exception.ResourceNotFoundException: <p>A requested resource could not be found</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.start_cost_estimation_request.StartCostEstimationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.start_cost_estimation_response.StartCostEstimationResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.start_cost_estimation

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.start_cost_estimation.async_start_cost_estimation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartCostEstimation")
        )
        input_: capo_devops_guru.types.start_cost_estimation_request.StartCostEstimationRequest = {
            "resource_collection": resource_collection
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

    async def update_event_sources_config(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
        event_sources: Optional[
            "capo_devops_guru.types.event_sources_config.EventSourcesConfig"
        ] = None,
    ) -> "capo_devops_guru.types.update_event_sources_config_response.UpdateEventSourcesConfigResponse":
        """<p>Enables or disables integration with a service that can be integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon CodeGuru Profiler, which can produce proactive recommendations which can be stored and viewed in DevOps Guru.</p>

        Args:
            event_sources (capo_devops_guru.types.event_sources_config.EventSourcesConfig, optional): <p>Configuration information about the integration of DevOps Guru as the Consumer via EventBridge with another AWS Service.</p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.update_event_sources_config_request.UpdateEventSourcesConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.update_event_sources_config_response.UpdateEventSourcesConfigResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.update_event_sources_config

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.update_event_sources_config.async_update_event_sources_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEventSourcesConfig")
        )
        input_: capo_devops_guru.types.update_event_sources_config_request.UpdateEventSourcesConfigRequest = {}
        if event_sources is not None:
            input_["event_sources"] = event_sources

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_resource_collection(
        self,
        *,
        action: "capo_devops_guru.types.update_resource_collection_action.UpdateResourceCollectionAction",
        resource_collection: "capo_devops_guru.types.update_resource_collection_filter.UpdateResourceCollectionFilter",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
    ) -> "capo_devops_guru.types.update_resource_collection_response.UpdateResourceCollectionResponse":
        """<p> Updates the collection of resources that DevOps Guru analyzes. The two types of Amazon Web Services resource collections supported are Amazon Web Services CloudFormation stacks and Amazon Web Services resources that contain the same Amazon Web Services tag. DevOps Guru can be configured to analyze the Amazon Web Services resources that are defined in the stacks or that are tagged using the same tag <i>key</i>. You can specify up to 500 Amazon Web Services CloudFormation stacks. This method also creates the IAM role required for you to use DevOps Guru. </p>

        Args:
            action (capo_devops_guru.types.update_resource_collection_action.UpdateResourceCollectionAction): <p> Specifies if the resource collection in the request is added or deleted to the resource collection. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.update_resource_collection_request.UpdateResourceCollectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.update_resource_collection_response.UpdateResourceCollectionResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.update_resource_collection

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.update_resource_collection.async_update_resource_collection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateResourceCollection")
        )
        input_: capo_devops_guru.types.update_resource_collection_request.UpdateResourceCollectionRequest = {
            "action": action,
            "resource_collection": resource_collection,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_service_integration(
        self,
        *,
        service_integration: "capo_devops_guru.types.update_service_integration_config.UpdateServiceIntegrationConfig",
        config_overrides: Optional[AsyncDevOpsGuruClientConfig] = None,
    ) -> "capo_devops_guru.types.update_service_integration_response.UpdateServiceIntegrationResponse":
        """<p> Enables or disables integration with a service that can be integrated with DevOps Guru. The one service that can be integrated with DevOps Guru is Amazon Web Services Systems Manager, which can be used to create an OpsItem for each generated insight. </p>

        Args:
            service_integration (capo_devops_guru.types.update_service_integration_config.UpdateServiceIntegrationConfig): <p> An <code>IntegratedServiceConfig</code> object used to specify the integrated service you want to update, and whether you want to update it to enabled or disabled. </p>

        Raises:
            capo_devops_guru.errors.access_denied_exception.AccessDeniedException: <p> You don't have permissions to perform the requested operation. The user or role that is making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html">Access Management</a> in the <i>IAM User Guide</i>. </p>
            capo_devops_guru.errors.conflict_exception.ConflictException: <p> An exception that is thrown when a conflict occurs. </p>
            capo_devops_guru.errors.internal_server_exception.InternalServerException: <p>An internal failure in an Amazon service occurred.</p>
            capo_devops_guru.errors.throttling_exception.ThrottlingException: <p>The request was denied due to a request throttling.</p>
            capo_devops_guru.errors.validation_exception.ValidationException: <p> Contains information about data passed in to a field during a request that is not valid. </p>
            capo_devops_guru.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_guru.types.update_service_integration_request.UpdateServiceIntegrationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_guru.types.update_service_integration_response.UpdateServiceIntegrationResponse"
        ]:
            import capo_devops_guru._operations.capstone_control_plane_service.update_service_integration

            (
                output,
                http_response,
            ) = await capo_devops_guru._operations.capstone_control_plane_service.update_service_integration.async_update_service_integration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateServiceIntegration")
        )
        input_: capo_devops_guru.types.update_service_integration_request.UpdateServiceIntegrationRequest = {
            "service_integration": service_integration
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
