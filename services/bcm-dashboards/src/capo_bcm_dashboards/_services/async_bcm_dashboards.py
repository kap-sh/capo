"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#AWSBCMDashboardsService``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_bcm_dashboards._auth._signers
import capo_bcm_dashboards._auth._sigv4
from capo_bcm_dashboards._auth._identity import Credentials
from capo_bcm_dashboards._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_bcm_dashboards._auth._zapros_handler import AuthMiddleware
from capo_bcm_dashboards._pagination import resolve_path as _resolve_path
from capo_bcm_dashboards._services._aws_config import aaws_config
from capo_bcm_dashboards._services._pipeline import (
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
    import capo_bcm_dashboards.types.client_token
    import capo_bcm_dashboards.types.create_dashboard_request
    import capo_bcm_dashboards.types.create_dashboard_response
    import capo_bcm_dashboards.types.create_scheduled_report_request
    import capo_bcm_dashboards.types.create_scheduled_report_response
    import capo_bcm_dashboards.types.dashboard_arn
    import capo_bcm_dashboards.types.dashboard_name
    import capo_bcm_dashboards.types.dashboard_reference
    import capo_bcm_dashboards.types.date_time_range
    import capo_bcm_dashboards.types.delete_dashboard_request
    import capo_bcm_dashboards.types.delete_dashboard_response
    import capo_bcm_dashboards.types.delete_scheduled_report_request
    import capo_bcm_dashboards.types.delete_scheduled_report_response
    import capo_bcm_dashboards.types.description
    import capo_bcm_dashboards.types.execute_scheduled_report_request
    import capo_bcm_dashboards.types.execute_scheduled_report_response
    import capo_bcm_dashboards.types.get_dashboard_request
    import capo_bcm_dashboards.types.get_dashboard_response
    import capo_bcm_dashboards.types.get_resource_policy_request
    import capo_bcm_dashboards.types.get_resource_policy_response
    import capo_bcm_dashboards.types.get_scheduled_report_request
    import capo_bcm_dashboards.types.get_scheduled_report_response
    import capo_bcm_dashboards.types.list_dashboards_request
    import capo_bcm_dashboards.types.list_dashboards_response
    import capo_bcm_dashboards.types.list_scheduled_reports_request
    import capo_bcm_dashboards.types.list_scheduled_reports_response
    import capo_bcm_dashboards.types.list_tags_for_resource_request
    import capo_bcm_dashboards.types.list_tags_for_resource_response
    import capo_bcm_dashboards.types.max_results
    import capo_bcm_dashboards.types.next_page_token
    import capo_bcm_dashboards.types.resource_arn
    import capo_bcm_dashboards.types.resource_tag_key_list
    import capo_bcm_dashboards.types.resource_tag_list
    import capo_bcm_dashboards.types.schedule_config
    import capo_bcm_dashboards.types.scheduled_report_arn
    import capo_bcm_dashboards.types.scheduled_report_input
    import capo_bcm_dashboards.types.scheduled_report_name
    import capo_bcm_dashboards.types.scheduled_report_summary
    import capo_bcm_dashboards.types.service_role_arn
    import capo_bcm_dashboards.types.tag_resource_request
    import capo_bcm_dashboards.types.tag_resource_response
    import capo_bcm_dashboards.types.untag_resource_request
    import capo_bcm_dashboards.types.untag_resource_response
    import capo_bcm_dashboards.types.update_dashboard_request
    import capo_bcm_dashboards.types.update_dashboard_response
    import capo_bcm_dashboards.types.update_scheduled_report_request
    import capo_bcm_dashboards.types.update_scheduled_report_response
    import capo_bcm_dashboards.types.widget_id_list
    import capo_bcm_dashboards.types.widget_list


class AsyncBCMDashboardsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncBCMDashboardsClient:
    """A client for the ``BCMDashboards`` service.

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
        self._config = AsyncBCMDashboardsClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncBCMDashboardsClientConfig = config_overrides or {}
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

    async def create_dashboard(
        self,
        *,
        name: "capo_bcm_dashboards.types.dashboard_name.DashboardName",
        widgets: "capo_bcm_dashboards.types.widget_list.WidgetList",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        description: Optional[
            "capo_bcm_dashboards.types.description.Description"
        ] = None,
        resource_tags: Optional[
            "capo_bcm_dashboards.types.resource_tag_list.ResourceTagList"
        ] = None,
    ) -> "capo_bcm_dashboards.types.create_dashboard_response.CreateDashboardResponse":
        """<p>Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom widgets or use predefined widgets, arranging them in your preferred layout.</p>

        Args:
            name (str): <p>The name of the dashboard. The name must be unique within your account.</p>
            description (str, optional): <p>A description of the dashboard's purpose or contents.</p>
            widgets (list[capo_bcm_dashboards.types.widget.Widget]): <p>An array of widget configurations that define the visualizations to be displayed in the dashboard. Each dashboard can contain up to 20 widgets.</p>
            resource_tags (list[capo_bcm_dashboards.types.resource_tag.ResourceTag], optional): <p>The tags to apply to the dashboard resource for organization and management.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Review the service quotas for Amazon Web Services Billing and Cost Management Dashboards and retry your request.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Creating a dashboard

            >>> await client.create_dashboard(name='cost-dashboards', description='Dashboard for tracking costs', widgets=[{'title': 'Monthly Cost Trend', 'width': 4, 'height': 7, 'horizontalOffset': 0, 'configs': [{'displayConfig': {'graph': {'costTrend': {'visualType': 'LINE'}}}, 'queryParameters': {'costAndUsage': {'granularity': 'MONTHLY', 'groupBy': [{'key': 'SERVICE', 'type': 'DIMENSION'}], 'metrics': ['UnblendedCost'], 'timeRange': {'endTime': {'type': 'RELATIVE', 'value': 'now'}, 'startTime': {'type': 'RELATIVE', 'value': '-9M'}}}}}]}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.create_dashboard_request.CreateDashboardRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.create_dashboard_response.CreateDashboardResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.create_dashboard

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.create_dashboard.async_create_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDashboard")
        )
        input_: capo_bcm_dashboards.types.create_dashboard_request.CreateDashboardRequest = {
            "name": name,
            "widgets": widgets,
        }
        if description is not None:
            input_["description"] = description
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_scheduled_report(
        self,
        *,
        scheduled_report: "capo_bcm_dashboards.types.scheduled_report_input.ScheduledReportInput",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        resource_tags: Optional[
            "capo_bcm_dashboards.types.resource_tag_list.ResourceTagList"
        ] = None,
        client_token: Optional[
            "capo_bcm_dashboards.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bcm_dashboards.types.create_scheduled_report_response.CreateScheduledReportResponse":
        """<p>Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery time.</p>

        Args:
            scheduled_report (capo_bcm_dashboards.types.scheduled_report_input.ScheduledReportInput): <p>The configuration for the scheduled report, including the dashboard to report on, the schedule, and the execution role that the service will use to generate the dashboard snapshot.</p>
            resource_tags (list[capo_bcm_dashboards.types.resource_tag.ResourceTag], optional): <p>The tags to apply to the scheduled report resource for organization and management.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to create a resource that already exists or is being created.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Review the service quotas for Amazon Web Services Billing and Cost Management Dashboards and retry your request.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.create_scheduled_report_request.CreateScheduledReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.create_scheduled_report_response.CreateScheduledReportResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.create_scheduled_report

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.create_scheduled_report.async_create_scheduled_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateScheduledReport")
        )
        input_: capo_bcm_dashboards.types.create_scheduled_report_request.CreateScheduledReportRequest = {
            "scheduled_report": scheduled_report
        }
        if resource_tags is not None:
            input_["resource_tags"] = resource_tags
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

    async def delete_dashboard(
        self,
        *,
        arn: "capo_bcm_dashboards.types.dashboard_arn.DashboardArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.delete_dashboard_response.DeleteDashboardResponse":
        """<p>Deletes a specified dashboard. This action cannot be undone.</p>

        Args:
            arn (str): <p>The ARN of the dashboard to be deleted.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deleting a dashboard

            >>> await client.delete_dashboard(arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.delete_dashboard_request.DeleteDashboardRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.delete_dashboard_response.DeleteDashboardResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.delete_dashboard

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.delete_dashboard.async_delete_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDashboard")
        )
        input_: capo_bcm_dashboards.types.delete_dashboard_request.DeleteDashboardRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_scheduled_report(
        self,
        *,
        arn: "capo_bcm_dashboards.types.scheduled_report_arn.ScheduledReportArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.delete_scheduled_report_response.DeleteScheduledReportResponse":
        """<p>Deletes a specified scheduled report. This is an irreversible operation.</p>

        Args:
            arn (str): <p>The ARN of the scheduled report to delete.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.delete_scheduled_report_request.DeleteScheduledReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.delete_scheduled_report_response.DeleteScheduledReportResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.delete_scheduled_report

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.delete_scheduled_report.async_delete_scheduled_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteScheduledReport")
        )
        input_: capo_bcm_dashboards.types.delete_scheduled_report_request.DeleteScheduledReportRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def execute_scheduled_report(
        self,
        *,
        arn: "capo_bcm_dashboards.types.scheduled_report_arn.ScheduledReportArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        client_token: Optional[
            "capo_bcm_dashboards.types.client_token.ClientToken"
        ] = None,
        dry_run: Optional[bool] = None,
    ) -> "capo_bcm_dashboards.types.execute_scheduled_report_response.ExecuteScheduledReportResponse":
        """<p>Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report must be in <code>ENABLED</code> state. Calling this operation on a <code>DISABLED</code> scheduled report returns a <code>ValidationException</code>.</p> <note> <p>If a <code>clientToken</code> is provided, the service uses it for idempotency. Requests with the same client token will not trigger a new execution within the same minute.</p> </note>

        Args:
            arn (str): <p>The ARN of the scheduled report to execute.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>
            dry_run (bool, optional): <p>When set to <code>true</code>, validates the scheduled report configuration without triggering an actual execution.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to create a resource that already exists or is being created.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.execute_scheduled_report_request.ExecuteScheduledReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.execute_scheduled_report_response.ExecuteScheduledReportResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.execute_scheduled_report

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.execute_scheduled_report.async_execute_scheduled_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExecuteScheduledReport")
        )
        input_: capo_bcm_dashboards.types.execute_scheduled_report_request.ExecuteScheduledReportRequest = {
            "arn": arn
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_dashboard(
        self,
        *,
        arn: "capo_bcm_dashboards.types.dashboard_arn.DashboardArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.get_dashboard_response.GetDashboardResponse":
        """<p>Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.</p>

        Args:
            arn (str): <p>The ARN of the dashboard to retrieve. This is required to uniquely identify the dashboard.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting information about a dashboard

            >>> await client.get_dashboard(arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.get_dashboard_request.GetDashboardRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.get_dashboard_response.GetDashboardResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_dashboard

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_dashboard.async_get_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDashboard")
        )
        input_: capo_bcm_dashboards.types.get_dashboard_request.GetDashboardRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_policy(
        self,
        *,
        resource_arn: "capo_bcm_dashboards.types.dashboard_arn.DashboardArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Retrieves the resource-based policy attached to a dashboard, showing sharing configurations and permissions.</p>

        Args:
            resource_arn (str): <p>The ARN of the dashboard whose resource-based policy you want to retrieve.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Getting resource policy for a resource

            >>> await client.get_resource_policy(resource_arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_bcm_dashboards.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_scheduled_report(
        self,
        *,
        arn: "capo_bcm_dashboards.types.scheduled_report_arn.ScheduledReportArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.get_scheduled_report_response.GetScheduledReportResponse":
        """<p>Retrieves the configuration and metadata of a specified scheduled report.</p>

        Args:
            arn (str): <p>The ARN of the scheduled report to retrieve.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.get_scheduled_report_request.GetScheduledReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.get_scheduled_report_response.GetScheduledReportResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_scheduled_report

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.get_scheduled_report.async_get_scheduled_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetScheduledReport")
        )
        input_: capo_bcm_dashboards.types.get_scheduled_report_request.GetScheduledReportRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_dashboards(
        self,
        *,
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        max_results: Optional[
            "capo_bcm_dashboards.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_bcm_dashboards.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "capo_bcm_dashboards.types.list_dashboards_response.ListDashboardsResponse":
        """<p>Returns a list of all dashboards in your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single call. The default value is 20.</p>
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing dashboards for a user

            >>> await client.list_dashboards()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.list_dashboards_request.ListDashboardsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.list_dashboards_response.ListDashboardsResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_dashboards

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_dashboards.async_list_dashboards(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDashboards")
        )
        input_: capo_bcm_dashboards.types.list_dashboards_request.ListDashboardsRequest = {}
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

    async def iter_list_dashboards(
        self,
        *,
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        max_results: Optional[
            "capo_bcm_dashboards.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_bcm_dashboards.types.next_page_token.NextPageToken"
        ] = None,
    ) -> "AsyncIterator[capo_bcm_dashboards.types.dashboard_reference.DashboardReference]":
        _token = next_token
        while True:
            _response = await self.list_dashboards(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("dashboards",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_scheduled_reports(
        self,
        *,
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        next_token: Optional[
            "capo_bcm_dashboards.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_bcm_dashboards.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_bcm_dashboards.types.list_scheduled_reports_response.ListScheduledReportsResponse":
        """<p>Returns a list of scheduled reports in your account.</p>

        Args:
            next_token (str, optional): <p>The token for the next page of results. Use the value returned in the previous response.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single call. Valid range is 1 to 100. The default value is 50.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.list_scheduled_reports_request.ListScheduledReportsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.list_scheduled_reports_response.ListScheduledReportsResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_scheduled_reports

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_scheduled_reports.async_list_scheduled_reports(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListScheduledReports")
        )
        input_: capo_bcm_dashboards.types.list_scheduled_reports_request.ListScheduledReportsRequest = {}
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

    async def iter_list_scheduled_reports(
        self,
        *,
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        next_token: Optional[
            "capo_bcm_dashboards.types.next_page_token.NextPageToken"
        ] = None,
        max_results: Optional[
            "capo_bcm_dashboards.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_bcm_dashboards.types.scheduled_report_summary.ScheduledReportSummary]":
        _token = next_token
        while True:
            _response = await self.list_scheduled_reports(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("scheduled_reports",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_bcm_dashboards.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns a list of all tags associated with a specified dashboard resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>

        Raises:
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Listing tags for a resource

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_bcm_dashboards.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_bcm_dashboards.types.resource_arn.ResourceArn",
        resource_tags: "capo_bcm_dashboards.types.resource_tag_list.ResourceTagList",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or updates tags for a specified dashboard resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>
            resource_tags (list[capo_bcm_dashboards.types.resource_tag.ResourceTag]): <p>The tags to add to the dashboard resource.</p>

        Raises:
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Adding tag(s) to a resource

            >>> await client.tag_resource(resource_arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh', resource_tags=[{'key': 'keyOne', 'value': 'valueOne'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.tag_resource

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_bcm_dashboards.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_bcm_dashboards.types.resource_arn.ResourceArn",
        resource_tag_keys: "capo_bcm_dashboards.types.resource_tag_key_list.ResourceTagKeyList",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
    ) -> "capo_bcm_dashboards.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes specified tags from a dashboard resource.</p>

        Args:
            resource_arn (str): <p>The unique identifier for the resource.</p>
            resource_tag_keys (list[str]): <p>The keys of the tags to remove from the dashboard resource.</p>

        Raises:
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Removing tag(s) from a resource

            >>> await client.untag_resource(resource_arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh', resource_tag_keys=['keyOne'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.untag_resource

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_bcm_dashboards.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_dashboard(
        self,
        *,
        arn: "capo_bcm_dashboards.types.dashboard_arn.DashboardArn",
        name: "capo_bcm_dashboards.types.dashboard_name.DashboardName",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        description: Optional[
            "capo_bcm_dashboards.types.description.Description"
        ] = None,
        widgets: Optional["capo_bcm_dashboards.types.widget_list.WidgetList"] = None,
    ) -> "capo_bcm_dashboards.types.update_dashboard_response.UpdateDashboardResponse":
        """<p>Updates an existing dashboard's properties, including its name, description, and widget configurations.</p>

        Args:
            arn (str): <p>The ARN of the dashboard to update.</p>
            name (str): <p>The new name for the dashboard.</p>
            description (str, optional): <p>The new description for the dashboard.</p>
            widgets (list[capo_bcm_dashboards.types.widget.Widget], optional): <p>The updated array of widget configurations for the dashboard. Replaces all existing widgets.</p>

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Updating a dashboard

            >>> await client.update_dashboard(arn='arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh', name='cost-dashboards-updated', description='Dashboard for tracking costs version 2', widgets=[{'title': 'Monthly Cost Trend', 'width': 4, 'height': 7, 'horizontalOffset': 2, 'configs': [{'displayConfig': {'graph': {'costTrend': {'visualType': 'LINE'}}}, 'queryParameters': {'costAndUsage': {'granularity': 'MONTHLY', 'groupBy': [{'key': 'SERVICE', 'type': 'DIMENSION'}], 'metrics': ['UnblendedCost'], 'timeRange': {'endTime': {'type': 'RELATIVE', 'value': 'now'}, 'startTime': {'type': 'RELATIVE', 'value': '-3M'}}}}}]}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.update_dashboard_request.UpdateDashboardRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.update_dashboard_response.UpdateDashboardResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.update_dashboard

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.update_dashboard.async_update_dashboard(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDashboard")
        )
        input_: capo_bcm_dashboards.types.update_dashboard_request.UpdateDashboardRequest = {
            "arn": arn,
            "name": name,
        }
        if description is not None:
            input_["description"] = description
        if widgets is not None:
            input_["widgets"] = widgets

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_scheduled_report(
        self,
        *,
        arn: "capo_bcm_dashboards.types.scheduled_report_arn.ScheduledReportArn",
        config_overrides: Optional[AsyncBCMDashboardsClientConfig] = None,
        name: Optional[
            "capo_bcm_dashboards.types.scheduled_report_name.ScheduledReportName"
        ] = None,
        description: Optional[
            "capo_bcm_dashboards.types.description.Description"
        ] = None,
        dashboard_arn: Optional[
            "capo_bcm_dashboards.types.dashboard_arn.DashboardArn"
        ] = None,
        scheduled_report_execution_role_arn: Optional[
            "capo_bcm_dashboards.types.service_role_arn.ServiceRoleArn"
        ] = None,
        schedule_config: Optional[
            "capo_bcm_dashboards.types.schedule_config.ScheduleConfig"
        ] = None,
        widget_ids: Optional[
            "capo_bcm_dashboards.types.widget_id_list.WidgetIdList"
        ] = None,
        widget_date_range_override: Optional[
            "capo_bcm_dashboards.types.date_time_range.DateTimeRange"
        ] = None,
        clear_widget_ids: Optional[bool] = None,
        clear_widget_date_range_override: Optional[bool] = None,
    ) -> "capo_bcm_dashboards.types.update_scheduled_report_response.UpdateScheduledReportResponse":
        """<p>Updates an existing scheduled report's properties, including its name, description, schedule configuration, and widget settings. Only the parameters included in the request are updated; all other properties remain unchanged.</p>

        Args:
            arn (str): <p>The ARN of the scheduled report to update.</p>
            name (str, optional): <p>The new name for the scheduled report.</p>
            description (str, optional): <p>The new description for the scheduled report.</p>
            dashboard_arn (str, optional): <p>The ARN of the dashboard to associate with the scheduled report.</p>
            scheduled_report_execution_role_arn (str, optional): <p>The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost Management Dashboards will assume this IAM role while executing the scheduled report.</p>
            schedule_config (capo_bcm_dashboards.types.schedule_config.ScheduleConfig, optional): <p>The updated schedule configuration for the report.</p>
            widget_ids (list[str], optional): <p>The list of widget identifiers to include in the scheduled report. If not specified, all widgets in the dashboard are included.</p>
            widget_date_range_override (capo_bcm_dashboards.types.date_time_range.DateTimeRange, optional): <p>The date range override to apply to widgets in the scheduled report.</p>
            clear_widget_ids (bool, optional): Set to true to clear existing widgetIds.
            clear_widget_date_range_override (bool, optional): Set to true to clear existing widgetDateRangeOverride.

        Raises:
            capo_bcm_dashboards.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action. Verify your IAM permissions and any resource policies.</p>
            capo_bcm_dashboards.errors.conflict_exception.ConflictException: <p>The request could not be completed due to a conflict with the current state of the resource. For example, attempting to create a resource that already exists or is being created.</p>
            capo_bcm_dashboards.errors.internal_server_exception.InternalServerException: <p>An internal error occurred while processing the request. Retry your request. If the problem persists, contact Amazon Web Services Support.</p>
            capo_bcm_dashboards.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource (dashboard, policy, or widget) was not found. Verify the ARN and try again.</p>
            capo_bcm_dashboards.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of requests and use exponential backoff.</p>
            capo_bcm_dashboards.errors.validation_exception.ValidationException: <p>The input parameters do not satisfy the requirements. Check the error message for specific validation details.</p>
            capo_bcm_dashboards.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bcm_dashboards.types.update_scheduled_report_request.UpdateScheduledReportRequest]",
        ) -> AsyncOperationResponse[
            "capo_bcm_dashboards.types.update_scheduled_report_response.UpdateScheduledReportResponse"
        ]:
            import capo_bcm_dashboards._operations.awsbcm_dashboards_service.update_scheduled_report

            (
                output,
                http_response,
            ) = await capo_bcm_dashboards._operations.awsbcm_dashboards_service.update_scheduled_report.async_update_scheduled_report(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateScheduledReport")
        )
        input_: capo_bcm_dashboards.types.update_scheduled_report_request.UpdateScheduledReportRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if dashboard_arn is not None:
            input_["dashboard_arn"] = dashboard_arn
        if scheduled_report_execution_role_arn is not None:
            input_["scheduled_report_execution_role_arn"] = (
                scheduled_report_execution_role_arn
            )
        if schedule_config is not None:
            input_["schedule_config"] = schedule_config
        if widget_ids is not None:
            input_["widget_ids"] = widget_ids
        if widget_date_range_override is not None:
            input_["widget_date_range_override"] = widget_date_range_override
        if clear_widget_ids is not None:
            input_["clear_widget_ids"] = clear_widget_ids
        if clear_widget_date_range_override is not None:
            input_["clear_widget_date_range_override"] = (
                clear_widget_date_range_override
            )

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
