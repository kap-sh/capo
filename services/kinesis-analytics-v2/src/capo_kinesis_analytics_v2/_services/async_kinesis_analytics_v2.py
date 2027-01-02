"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#KinesisAnalytics_20180523``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_kinesis_analytics_v2._auth._signers
import capo_kinesis_analytics_v2._auth._sigv4
from capo_kinesis_analytics_v2._auth._identity import Credentials
from capo_kinesis_analytics_v2._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_kinesis_analytics_v2._auth._zapros_handler import AuthMiddleware
from capo_kinesis_analytics_v2._pagination import resolve_path as _resolve_path
from capo_kinesis_analytics_v2._services._aws_config import aaws_config
from capo_kinesis_analytics_v2._services._pipeline import (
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
    import capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_request
    import capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_response
    import capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_request
    import capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_response
    import capo_kinesis_analytics_v2.types.add_application_input_request
    import capo_kinesis_analytics_v2.types.add_application_input_response
    import capo_kinesis_analytics_v2.types.add_application_output_request
    import capo_kinesis_analytics_v2.types.add_application_output_response
    import capo_kinesis_analytics_v2.types.add_application_reference_data_source_request
    import capo_kinesis_analytics_v2.types.add_application_reference_data_source_response
    import capo_kinesis_analytics_v2.types.add_application_vpc_configuration_request
    import capo_kinesis_analytics_v2.types.add_application_vpc_configuration_response
    import capo_kinesis_analytics_v2.types.application_configuration
    import capo_kinesis_analytics_v2.types.application_configuration_update
    import capo_kinesis_analytics_v2.types.application_description
    import capo_kinesis_analytics_v2.types.application_maintenance_configuration_update
    import capo_kinesis_analytics_v2.types.application_mode
    import capo_kinesis_analytics_v2.types.application_name
    import capo_kinesis_analytics_v2.types.application_operation_info
    import capo_kinesis_analytics_v2.types.application_summary
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.application_version_summary
    import capo_kinesis_analytics_v2.types.boolean_object
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_option_updates
    import capo_kinesis_analytics_v2.types.cloud_watch_logging_options
    import capo_kinesis_analytics_v2.types.conditional_token
    import capo_kinesis_analytics_v2.types.create_application_presigned_url_request
    import capo_kinesis_analytics_v2.types.create_application_presigned_url_response
    import capo_kinesis_analytics_v2.types.create_application_request
    import capo_kinesis_analytics_v2.types.create_application_response
    import capo_kinesis_analytics_v2.types.create_application_snapshot_request
    import capo_kinesis_analytics_v2.types.create_application_snapshot_response
    import capo_kinesis_analytics_v2.types.create_snapshot_request
    import capo_kinesis_analytics_v2.types.create_snapshot_response
    import capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_request
    import capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_response
    import capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_request
    import capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_response
    import capo_kinesis_analytics_v2.types.delete_application_output_request
    import capo_kinesis_analytics_v2.types.delete_application_output_response
    import capo_kinesis_analytics_v2.types.delete_application_reference_data_source_request
    import capo_kinesis_analytics_v2.types.delete_application_reference_data_source_response
    import capo_kinesis_analytics_v2.types.delete_application_request
    import capo_kinesis_analytics_v2.types.delete_application_response
    import capo_kinesis_analytics_v2.types.delete_application_snapshot_request
    import capo_kinesis_analytics_v2.types.delete_application_snapshot_response
    import capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_request
    import capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_response
    import capo_kinesis_analytics_v2.types.delete_snapshot_request
    import capo_kinesis_analytics_v2.types.delete_snapshot_response
    import capo_kinesis_analytics_v2.types.describe_application_operation_request
    import capo_kinesis_analytics_v2.types.describe_application_operation_response
    import capo_kinesis_analytics_v2.types.describe_application_request
    import capo_kinesis_analytics_v2.types.describe_application_response
    import capo_kinesis_analytics_v2.types.describe_application_snapshot_request
    import capo_kinesis_analytics_v2.types.describe_application_snapshot_response
    import capo_kinesis_analytics_v2.types.describe_application_version_request
    import capo_kinesis_analytics_v2.types.describe_application_version_response
    import capo_kinesis_analytics_v2.types.describe_snapshot_operation_request
    import capo_kinesis_analytics_v2.types.describe_snapshot_operation_response
    import capo_kinesis_analytics_v2.types.describe_snapshot_request
    import capo_kinesis_analytics_v2.types.describe_snapshot_response
    import capo_kinesis_analytics_v2.types.discover_input_schema_request
    import capo_kinesis_analytics_v2.types.discover_input_schema_response
    import capo_kinesis_analytics_v2.types.export_destination_configuration
    import capo_kinesis_analytics_v2.types.export_snapshot_request
    import capo_kinesis_analytics_v2.types.export_snapshot_response
    import capo_kinesis_analytics_v2.types.id
    import capo_kinesis_analytics_v2.types.import_snapshot_request
    import capo_kinesis_analytics_v2.types.import_snapshot_response
    import capo_kinesis_analytics_v2.types.import_source_configuration
    import capo_kinesis_analytics_v2.types.input
    import capo_kinesis_analytics_v2.types.input_processing_configuration
    import capo_kinesis_analytics_v2.types.input_starting_position_configuration
    import capo_kinesis_analytics_v2.types.kinesis_analytics_arn
    import capo_kinesis_analytics_v2.types.list_application_operations_input_limit
    import capo_kinesis_analytics_v2.types.list_application_operations_request
    import capo_kinesis_analytics_v2.types.list_application_operations_response
    import capo_kinesis_analytics_v2.types.list_application_snapshots_request
    import capo_kinesis_analytics_v2.types.list_application_snapshots_response
    import capo_kinesis_analytics_v2.types.list_application_versions_input_limit
    import capo_kinesis_analytics_v2.types.list_application_versions_request
    import capo_kinesis_analytics_v2.types.list_application_versions_response
    import capo_kinesis_analytics_v2.types.list_applications_input_limit
    import capo_kinesis_analytics_v2.types.list_applications_request
    import capo_kinesis_analytics_v2.types.list_applications_response
    import capo_kinesis_analytics_v2.types.list_snapshot_operations_limit
    import capo_kinesis_analytics_v2.types.list_snapshot_operations_request
    import capo_kinesis_analytics_v2.types.list_snapshot_operations_response
    import capo_kinesis_analytics_v2.types.list_snapshots_input_limit
    import capo_kinesis_analytics_v2.types.list_snapshots_limit
    import capo_kinesis_analytics_v2.types.list_snapshots_request
    import capo_kinesis_analytics_v2.types.list_snapshots_response
    import capo_kinesis_analytics_v2.types.list_tags_for_resource_request
    import capo_kinesis_analytics_v2.types.list_tags_for_resource_response
    import capo_kinesis_analytics_v2.types.next_token
    import capo_kinesis_analytics_v2.types.operation
    import capo_kinesis_analytics_v2.types.operation_id
    import capo_kinesis_analytics_v2.types.operation_status
    import capo_kinesis_analytics_v2.types.output
    import capo_kinesis_analytics_v2.types.reference_data_source
    import capo_kinesis_analytics_v2.types.resource_arn
    import capo_kinesis_analytics_v2.types.role_arn
    import capo_kinesis_analytics_v2.types.rollback_application_request
    import capo_kinesis_analytics_v2.types.rollback_application_response
    import capo_kinesis_analytics_v2.types.run_configuration
    import capo_kinesis_analytics_v2.types.run_configuration_update
    import capo_kinesis_analytics_v2.types.runtime_environment
    import capo_kinesis_analytics_v2.types.s3_configuration
    import capo_kinesis_analytics_v2.types.session_expiration_duration_in_seconds
    import capo_kinesis_analytics_v2.types.snapshot_details
    import capo_kinesis_analytics_v2.types.snapshot_encryption_configuration
    import capo_kinesis_analytics_v2.types.snapshot_format
    import capo_kinesis_analytics_v2.types.snapshot_info
    import capo_kinesis_analytics_v2.types.snapshot_initiator
    import capo_kinesis_analytics_v2.types.snapshot_initiator_operation
    import capo_kinesis_analytics_v2.types.snapshot_name
    import capo_kinesis_analytics_v2.types.snapshot_operation
    import capo_kinesis_analytics_v2.types.snapshot_operation_id
    import capo_kinesis_analytics_v2.types.snapshot_operation_info
    import capo_kinesis_analytics_v2.types.snapshot_operation_status
    import capo_kinesis_analytics_v2.types.snapshot_status
    import capo_kinesis_analytics_v2.types.snapshot_v2_description
    import capo_kinesis_analytics_v2.types.snapshot_v2_name
    import capo_kinesis_analytics_v2.types.start_application_request
    import capo_kinesis_analytics_v2.types.start_application_response
    import capo_kinesis_analytics_v2.types.stop_application_request
    import capo_kinesis_analytics_v2.types.stop_application_response
    import capo_kinesis_analytics_v2.types.tag_keys
    import capo_kinesis_analytics_v2.types.tag_resource_request
    import capo_kinesis_analytics_v2.types.tag_resource_response
    import capo_kinesis_analytics_v2.types.tags
    import capo_kinesis_analytics_v2.types.timestamp
    import capo_kinesis_analytics_v2.types.untag_resource_request
    import capo_kinesis_analytics_v2.types.untag_resource_response
    import capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_request
    import capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_response
    import capo_kinesis_analytics_v2.types.update_application_request
    import capo_kinesis_analytics_v2.types.update_application_response
    import capo_kinesis_analytics_v2.types.url_type
    import capo_kinesis_analytics_v2.types.vpc_configuration


class AsyncKinesisAnalyticsV2ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncKinesisAnalyticsV2Client:
    """A client for the ``KinesisAnalyticsV2`` service.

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
        self._config = AsyncKinesisAnalyticsV2ClientConfig(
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
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncKinesisAnalyticsV2ClientConfig = config_overrides or {}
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

    async def add_application_cloud_watch_logging_option(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        cloud_watch_logging_option: "capo_kinesis_analytics_v2.types.cloud_watch_logging_option.CloudWatchLoggingOption",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        current_application_version_id: Optional[
            "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
        ] = None,
        conditional_token: Optional[
            "capo_kinesis_analytics_v2.types.conditional_token.ConditionalToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_response.AddApplicationCloudWatchLoggingOptionResponse":
        """<p>Adds an Amazon CloudWatch log stream to monitor application configuration errors.</p>

        Args:
            application_name (str): <p>The Kinesis Data Analytics application name.</p>
            current_application_version_id (int, optional): <p>The version ID of the SQL-based Kinesis Data Analytics application. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>.You can retrieve the application version ID using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            cloud_watch_logging_option (capo_kinesis_analytics_v2.types.cloud_watch_logging_option.CloudWatchLoggingOption): <p>Provides the Amazon CloudWatch log stream Amazon Resource Name (ARN). </p>
            conditional_token (str, optional): <p>A value you use to implement strong concurrency for application updates. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You get the application's current <code>ConditionalToken</code> using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_request.AddApplicationCloudWatchLoggingOptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_response.AddApplicationCloudWatchLoggingOptionResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_cloud_watch_logging_option

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_cloud_watch_logging_option.async_add_application_cloud_watch_logging_option(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddApplicationCloudWatchLoggingOption")
        )
        input_: capo_kinesis_analytics_v2.types.add_application_cloud_watch_logging_option_request.AddApplicationCloudWatchLoggingOptionRequest = {
            "application_name": application_name,
            "cloud_watch_logging_option": cloud_watch_logging_option,
        }
        if current_application_version_id is not None:
            input_["current_application_version_id"] = current_application_version_id
        if conditional_token is not None:
            input_["conditional_token"] = conditional_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_application_input(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        input: "capo_kinesis_analytics_v2.types.input.Input",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_input_response.AddApplicationInputResponse":
        """<p> Adds a streaming source to your SQL-based Kinesis Data Analytics application. </p> <p>You can add a streaming source when you create an application, or you can use this operation to add a streaming source after you create an application. For more information, see <a>CreateApplication</a>.</p> <p>Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the <a>DescribeApplication</a> operation to find the current application version. </p>

        Args:
            application_name (str): <p>The name of your existing application to which you want to add the streaming source.</p>
            current_application_version_id (int): <p>The current version of your application. You must provide the <code>ApplicationVersionID</code> or the <code>ConditionalToken</code>.You can use the <a>DescribeApplication</a> operation to find the current application version.</p>
            input (capo_kinesis_analytics_v2.types.input.Input): <p>The <a>Input</a> to add.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.code_validation_exception.CodeValidationException: <p>The user-provided application code (query) is not valid. This can be a simple syntax error.</p>
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_input_request.AddApplicationInputRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_input_response.AddApplicationInputResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_input

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_input.async_add_application_input(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddApplicationInput")
        )
        input_: capo_kinesis_analytics_v2.types.add_application_input_request.AddApplicationInputRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "input": input,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_application_input_processing_configuration(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        input_id: "capo_kinesis_analytics_v2.types.id.Id",
        input_processing_configuration: "capo_kinesis_analytics_v2.types.input_processing_configuration.InputProcessingConfiguration",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_response.AddApplicationInputProcessingConfigurationResponse":
        """<p>Adds an <a>InputProcessingConfiguration</a> to a SQL-based Kinesis Data Analytics application. An input processor pre-processes records on the input stream before the application's SQL code executes. Currently, the only input processor available is <a href="https://docs.aws.amazon.com/lambda/">Amazon Lambda</a>.</p>

        Args:
            application_name (str): <p>The name of the application to which you want to add the input processing configuration.</p>
            current_application_version_id (int): <p>The version of the application to which you want to add the input processing configuration. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned.</p>
            input_id (str): <p>The ID of the input configuration to add the input processing configuration to. You can get a list of the input IDs for an application using the <a>DescribeApplication</a> operation.</p>
            input_processing_configuration (capo_kinesis_analytics_v2.types.input_processing_configuration.InputProcessingConfiguration): <p>The <a>InputProcessingConfiguration</a> to add to the application.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_request.AddApplicationInputProcessingConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_response.AddApplicationInputProcessingConfigurationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_input_processing_configuration

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_input_processing_configuration.async_add_application_input_processing_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AddApplicationInputProcessingConfiguration"),
        )
        input_: capo_kinesis_analytics_v2.types.add_application_input_processing_configuration_request.AddApplicationInputProcessingConfigurationRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "input_id": input_id,
            "input_processing_configuration": input_processing_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_application_output(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        output: "capo_kinesis_analytics_v2.types.output.Output",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_output_response.AddApplicationOutputResponse":
        """<p>Adds an external destination to your SQL-based Kinesis Data Analytics application.</p> <p>If you want Kinesis Data Analytics to deliver data from an in-application stream within your application to an external destination (such as an Kinesis data stream, a Kinesis Data Firehose delivery stream, or an Amazon Lambda function), you add the relevant configuration to your application using this operation. You can configure one or more outputs for your application. Each output configuration maps an in-application stream and an external destination.</p> <p> You can use one of the output configurations to deliver data from your in-application error stream to an external destination so that you can analyze the errors. </p> <p> Any configuration update, including adding a streaming source using this operation, results in a new version of the application. You can use the <a>DescribeApplication</a> operation to find the current application version.</p>

        Args:
            application_name (str): <p>The name of the application to which you want to add the output configuration.</p>
            current_application_version_id (int): <p>The version of the application to which you want to add the output configuration. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned. </p>
            output (capo_kinesis_analytics_v2.types.output.Output): <p>An array of objects, each describing one output configuration. In the output configuration, you specify the name of an in-application stream, a destination (that is, a Kinesis data stream, a Kinesis Data Firehose delivery stream, or an Amazon Lambda function), and record the formation to use when writing to the destination.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_output_request.AddApplicationOutputRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_output_response.AddApplicationOutputResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_output

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_output.async_add_application_output(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddApplicationOutput")
        )
        input_: capo_kinesis_analytics_v2.types.add_application_output_request.AddApplicationOutputRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "output": output,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_application_reference_data_source(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        reference_data_source: "capo_kinesis_analytics_v2.types.reference_data_source.ReferenceDataSource",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_reference_data_source_response.AddApplicationReferenceDataSourceResponse":
        """<p>Adds a reference data source to an existing SQL-based Kinesis Data Analytics application.</p> <p>Kinesis Data Analytics reads reference data (that is, an Amazon S3 object) and creates an in-application table within your application. In the request, you provide the source (S3 bucket name and object key name), name of the in-application table to create, and the necessary mapping information that describes how data in an Amazon S3 object maps to columns in the resulting in-application table.</p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            current_application_version_id (int): <p>The version of the application for which you are adding the reference data source. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned.</p>
            reference_data_source (capo_kinesis_analytics_v2.types.reference_data_source.ReferenceDataSource): <p>The reference data source can be an object in your Amazon S3 bucket. Kinesis Data Analytics reads the object and copies the data into the in-application table that is created. You provide an S3 bucket, object key name, and the resulting in-application table that is created. </p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_reference_data_source_request.AddApplicationReferenceDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_reference_data_source_response.AddApplicationReferenceDataSourceResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_reference_data_source

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_reference_data_source.async_add_application_reference_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddApplicationReferenceDataSource")
        )
        input_: capo_kinesis_analytics_v2.types.add_application_reference_data_source_request.AddApplicationReferenceDataSourceRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "reference_data_source": reference_data_source,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def add_application_vpc_configuration(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        vpc_configuration: "capo_kinesis_analytics_v2.types.vpc_configuration.VpcConfiguration",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        current_application_version_id: Optional[
            "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
        ] = None,
        conditional_token: Optional[
            "capo_kinesis_analytics_v2.types.conditional_token.ConditionalToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.add_application_vpc_configuration_response.AddApplicationVpcConfigurationResponse":
        """<p>Adds a Virtual Private Cloud (VPC) configuration to the application. Applications can use VPCs to store and access resources securely.</p> <p>Note the following about VPC configurations for Managed Service for Apache Flink applications:</p> <ul> <li> <p>VPC configurations are not supported for SQL applications.</p> </li> <li> <p>When a VPC is added to a Managed Service for Apache Flink application, the application can no longer be accessed from the Internet directly. To enable Internet access to the application, add an Internet gateway to your VPC.</p> </li> </ul>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            current_application_version_id (int, optional): <p>The version of the application to which you want to add the VPC configuration. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            vpc_configuration (capo_kinesis_analytics_v2.types.vpc_configuration.VpcConfiguration): <p>Description of the VPC to add to the application.</p>
            conditional_token (str, optional): <p>A value you use to implement strong concurrency for application updates. You must provide the <code>ApplicationVersionID</code> or the <code>ConditionalToken</code>. You get the application's current <code>ConditionalToken</code> using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.add_application_vpc_configuration_request.AddApplicationVpcConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.add_application_vpc_configuration_response.AddApplicationVpcConfigurationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_vpc_configuration

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.add_application_vpc_configuration.async_add_application_vpc_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AddApplicationVpcConfiguration")
        )
        input_: capo_kinesis_analytics_v2.types.add_application_vpc_configuration_request.AddApplicationVpcConfigurationRequest = {
            "application_name": application_name,
            "vpc_configuration": vpc_configuration,
        }
        if current_application_version_id is not None:
            input_["current_application_version_id"] = current_application_version_id
        if conditional_token is not None:
            input_["conditional_token"] = conditional_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        runtime_environment: "capo_kinesis_analytics_v2.types.runtime_environment.RuntimeEnvironment",
        service_execution_role: "capo_kinesis_analytics_v2.types.role_arn.RoleARN",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        application_description: Optional[
            "capo_kinesis_analytics_v2.types.application_description.ApplicationDescription"
        ] = None,
        application_configuration: Optional[
            "capo_kinesis_analytics_v2.types.application_configuration.ApplicationConfiguration"
        ] = None,
        cloud_watch_logging_options: Optional[
            "capo_kinesis_analytics_v2.types.cloud_watch_logging_options.CloudWatchLoggingOptions"
        ] = None,
        tags: Optional["capo_kinesis_analytics_v2.types.tags.Tags"] = None,
        application_mode: Optional[
            "capo_kinesis_analytics_v2.types.application_mode.ApplicationMode"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.create_application_response.CreateApplicationResponse":
        """<p>Creates a Managed Service for Apache Flink application. For information about creating a Managed Service for Apache Flink application, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/getting-started.html">Creating an Application</a>.</p>

        Args:
            application_name (str): <p>The name of your application (for example, <code>sample-app</code>).</p>
            application_description (str, optional): <p>A summary description of the application.</p>
            runtime_environment (capo_kinesis_analytics_v2.types.runtime_environment.RuntimeEnvironment): <p>The runtime environment for the application.</p>
            service_execution_role (str): <p>The IAM role used by the application to access Kinesis data streams, Kinesis Data Firehose delivery streams, Amazon S3 objects, and other external resources.</p>
            application_configuration (capo_kinesis_analytics_v2.types.application_configuration.ApplicationConfiguration, optional): <p>Use this parameter to configure the application.</p>
            cloud_watch_logging_options (list[capo_kinesis_analytics_v2.types.cloud_watch_logging_option.CloudWatchLoggingOption], optional): <p>Use this parameter to configure an Amazon CloudWatch log stream to monitor application configuration errors. </p>
            tags (list[capo_kinesis_analytics_v2.types.tag.Tag], optional): <p>A list of one or more tags to assign to the application. A tag is a key-value pair that identifies an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>
            application_mode (capo_kinesis_analytics_v2.types.application_mode.ApplicationMode, optional): <p>Use the <code>STREAMING</code> mode to create a Managed Service for Apache Flink application. To create a Managed Service for Apache Flink Studio notebook, use the <code>INTERACTIVE</code> mode.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.code_validation_exception.CodeValidationException: <p>The user-provided application code (query) is not valid. This can be a simple syntax error.</p>
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException: <p>Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.create_application_request.CreateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.create_application_response.CreateApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application.async_create_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplication")
        )
        input_: capo_kinesis_analytics_v2.types.create_application_request.CreateApplicationRequest = {
            "application_name": application_name,
            "runtime_environment": runtime_environment,
            "service_execution_role": service_execution_role,
        }
        if application_description is not None:
            input_["application_description"] = application_description
        if application_configuration is not None:
            input_["application_configuration"] = application_configuration
        if cloud_watch_logging_options is not None:
            input_["cloud_watch_logging_options"] = cloud_watch_logging_options
        if tags is not None:
            input_["tags"] = tags
        if application_mode is not None:
            input_["application_mode"] = application_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_application_presigned_url(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        url_type: "capo_kinesis_analytics_v2.types.url_type.UrlType",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        session_expiration_duration_in_seconds: Optional[
            "capo_kinesis_analytics_v2.types.session_expiration_duration_in_seconds.SessionExpirationDurationInSeconds"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.create_application_presigned_url_response.CreateApplicationPresignedUrlResponse":
        """<p>Creates and returns a URL that you can use to connect to an application's extension.</p> <p>The IAM role or user used to call this API defines the permissions to access the extension. After the presigned URL is created, no additional permission is required to access this URL. IAM authorization policies for this API are also enforced for every HTTP request that attempts to connect to the extension. </p> <p>You control the amount of time that the URL will be valid using the <code>SessionExpirationDurationInSeconds</code> parameter. If you do not provide this parameter, the returned URL is valid for twelve hours.</p> <note> <p>The URL that you get from a call to CreateApplicationPresignedUrl must be used within 3 minutes to be valid. If you first try to use the URL after the 3-minute limit expires, the service returns an HTTP 403 Forbidden error.</p> </note>

        Args:
            application_name (str): <p>The name of the application.</p>
            url_type (capo_kinesis_analytics_v2.types.url_type.UrlType): <p>The type of the extension for which to create and return a URL. Currently, the only valid extension URL type is <code>FLINK_DASHBOARD_URL</code>. </p>
            session_expiration_duration_in_seconds (int, optional): <p>The duration in seconds for which the returned URL will be valid.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.create_application_presigned_url_request.CreateApplicationPresignedUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.create_application_presigned_url_response.CreateApplicationPresignedUrlResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application_presigned_url

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application_presigned_url.async_create_application_presigned_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplicationPresignedUrl")
        )
        input_: capo_kinesis_analytics_v2.types.create_application_presigned_url_request.CreateApplicationPresignedUrlRequest = {
            "application_name": application_name,
            "url_type": url_type,
        }
        if session_expiration_duration_in_seconds is not None:
            input_["session_expiration_duration_in_seconds"] = (
                session_expiration_duration_in_seconds
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_application_snapshot(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_name.SnapshotName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.create_application_snapshot_response.CreateApplicationSnapshotResponse":
        """<p>Creates a snapshot of the application's state data.</p>

        Args:
            application_name (str): <p>The name of an existing application</p>
            snapshot_name (str): <p>An identifier for the application snapshot.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.create_application_snapshot_request.CreateApplicationSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.create_application_snapshot_response.CreateApplicationSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_application_snapshot.async_create_application_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplicationSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.create_application_snapshot_request.CreateApplicationSnapshotRequest = {
            "application_name": application_name,
            "snapshot_name": snapshot_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_snapshot(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        snapshot_description: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_v2_description.SnapshotV2Description"
        ] = None,
        tags: Optional["capo_kinesis_analytics_v2.types.tags.Tags"] = None,
    ) -> "capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse":
        """<p>Creates an enhanced snapshot of the state data of a running Managed Service for Apache Flink application. The application must be in the <code>RUNNING</code> status, use Apache Flink version 1.20 or later, and use the <code>ENHANCED_SNAPSHOTS</code> snapshot mode.</p> <p>This operation is asynchronous. The response returns the snapshot ARN with the <code>CREATING</code> status. To check the status of the snapshot, use <code>DescribeSnapshot</code>. To track the progress of the operation, use <code>DescribeSnapshotOperation</code>.</p> <p>An application can have only one <code>CreateSnapshot</code> operation in progress at a time. For information about limits, see <a href="https://docs.aws.amazon.com/managed-flink/latest/java/limits.html">Managed Service for Apache Flink Quotas</a>. For more information about snapshots, see <a href="https://docs.aws.amazon.com/managed-flink/latest/java/how-snapshots.html">Enhanced Snapshots</a>.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot. The name must be unique among the snapshots in your account and Region. You can't reuse the name of an existing snapshot, including a snapshot in the <code>FAILED</code> status, until you delete that snapshot. Names that begin with <code>SYSTEMSNAPSHOT</code> are reserved.</p>
            snapshot_description (str, optional): <p>A summary description of the snapshot.</p>
            tags (list[capo_kinesis_analytics_v2.types.tag.Tag], optional): <p>A list of one or more tags to assign to the snapshot. A tag is a key-value pair that identifies a snapshot. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException: <p>Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.create_snapshot_request.CreateSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.create_snapshot_response.CreateSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.create_snapshot.async_create_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.create_snapshot_request.CreateSnapshotRequest = {
            "application_name": application_name,
            "snapshot_name": snapshot_name,
        }
        if snapshot_description is not None:
            input_["snapshot_description"] = snapshot_description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        create_timestamp: "capo_kinesis_analytics_v2.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_response.DeleteApplicationResponse":
        """<p>Deletes the specified application. Managed Service for Apache Flink halts application execution and deletes the application.</p>

        Args:
            application_name (str): <p>The name of the application to delete.</p>
            create_timestamp (datetime.datetime): <p>Use the <code>DescribeApplication</code> operation to get this value.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_request.DeleteApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_response.DeleteApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application.async_delete_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplication")
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_request.DeleteApplicationRequest = {
            "application_name": application_name,
            "create_timestamp": create_timestamp,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_cloud_watch_logging_option(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        cloud_watch_logging_option_id: "capo_kinesis_analytics_v2.types.id.Id",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        current_application_version_id: Optional[
            "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
        ] = None,
        conditional_token: Optional[
            "capo_kinesis_analytics_v2.types.conditional_token.ConditionalToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_response.DeleteApplicationCloudWatchLoggingOptionResponse":
        """<p>Deletes an Amazon CloudWatch log stream from an SQL-based Kinesis Data Analytics application. </p>

        Args:
            application_name (str): <p>The application name.</p>
            current_application_version_id (int, optional): <p>The version ID of the application. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You can retrieve the application version ID using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            cloud_watch_logging_option_id (str): <p>The <code>CloudWatchLoggingOptionId</code> of the Amazon CloudWatch logging option to delete. You can get the <code>CloudWatchLoggingOptionId</code> by using the <a>DescribeApplication</a> operation. </p>
            conditional_token (str, optional): <p>A value you use to implement strong concurrency for application updates. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You get the application's current <code>ConditionalToken</code> using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_request.DeleteApplicationCloudWatchLoggingOptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_response.DeleteApplicationCloudWatchLoggingOptionResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_cloud_watch_logging_option

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_cloud_watch_logging_option.async_delete_application_cloud_watch_logging_option(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteApplicationCloudWatchLoggingOption"),
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_cloud_watch_logging_option_request.DeleteApplicationCloudWatchLoggingOptionRequest = {
            "application_name": application_name,
            "cloud_watch_logging_option_id": cloud_watch_logging_option_id,
        }
        if current_application_version_id is not None:
            input_["current_application_version_id"] = current_application_version_id
        if conditional_token is not None:
            input_["conditional_token"] = conditional_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_input_processing_configuration(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        input_id: "capo_kinesis_analytics_v2.types.id.Id",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_response.DeleteApplicationInputProcessingConfigurationResponse":
        """<p>Deletes an <a>InputProcessingConfiguration</a> from an input.</p>

        Args:
            application_name (str): <p>The name of the application.</p>
            current_application_version_id (int): <p>The application version. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned. </p>
            input_id (str): <p>The ID of the input configuration from which to delete the input processing configuration. You can get a list of the input IDs for an application by using the <a>DescribeApplication</a> operation.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_request.DeleteApplicationInputProcessingConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_response.DeleteApplicationInputProcessingConfigurationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_input_processing_configuration

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_input_processing_configuration.async_delete_application_input_processing_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteApplicationInputProcessingConfiguration"),
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_input_processing_configuration_request.DeleteApplicationInputProcessingConfigurationRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "input_id": input_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_output(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        output_id: "capo_kinesis_analytics_v2.types.id.Id",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_output_response.DeleteApplicationOutputResponse":
        """<p>Deletes the output destination configuration from your SQL-based Kinesis Data Analytics application's configuration. Kinesis Data Analytics will no longer write data from the corresponding in-application stream to the external output destination.</p>

        Args:
            application_name (str): <p>The application name.</p>
            current_application_version_id (int): <p>The application version. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned. </p>
            output_id (str): <p>The ID of the configuration to delete. Each output configuration that is added to the application (either when the application is created or later) using the <a>AddApplicationOutput</a> operation has a unique ID. You need to provide the ID to uniquely identify the output configuration that you want to delete from the application configuration. You can use the <a>DescribeApplication</a> operation to get the specific <code>OutputId</code>. </p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_output_request.DeleteApplicationOutputRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_output_response.DeleteApplicationOutputResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_output

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_output.async_delete_application_output(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplicationOutput")
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_output_request.DeleteApplicationOutputRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "output_id": output_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_reference_data_source(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        reference_id: "capo_kinesis_analytics_v2.types.id.Id",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_reference_data_source_response.DeleteApplicationReferenceDataSourceResponse":
        """<p>Deletes a reference data source configuration from the specified SQL-based Kinesis Data Analytics application's configuration.</p> <p>If the application is running, Kinesis Data Analytics immediately removes the in-application table that you created using the <a>AddApplicationReferenceDataSource</a> operation. </p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            current_application_version_id (int): <p>The current application version. You can use the <a>DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned.</p>
            reference_id (str): <p>The ID of the reference data source. When you add a reference data source to your application using the <a>AddApplicationReferenceDataSource</a>, Kinesis Data Analytics assigns an ID. You can use the <a>DescribeApplication</a> operation to get the reference ID. </p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_reference_data_source_request.DeleteApplicationReferenceDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_reference_data_source_response.DeleteApplicationReferenceDataSourceResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_reference_data_source

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_reference_data_source.async_delete_application_reference_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplicationReferenceDataSource")
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_reference_data_source_request.DeleteApplicationReferenceDataSourceRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
            "reference_id": reference_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_snapshot(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_name.SnapshotName",
        snapshot_creation_timestamp: "capo_kinesis_analytics_v2.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_snapshot_response.DeleteApplicationSnapshotResponse":
        """<p>Deletes a snapshot of application state.</p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            snapshot_name (str): <p>The identifier for the snapshot delete.</p>
            snapshot_creation_timestamp (datetime.datetime): <p>The creation timestamp of the application snapshot to delete. You can retrieve this value using <a>DescribeApplicationSnapshot</a> or <a>ListApplicationSnapshots</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_snapshot_request.DeleteApplicationSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_snapshot_response.DeleteApplicationSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_snapshot.async_delete_application_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplicationSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_snapshot_request.DeleteApplicationSnapshotRequest = {
            "application_name": application_name,
            "snapshot_name": snapshot_name,
            "snapshot_creation_timestamp": snapshot_creation_timestamp,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_application_vpc_configuration(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        vpc_configuration_id: "capo_kinesis_analytics_v2.types.id.Id",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        current_application_version_id: Optional[
            "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
        ] = None,
        conditional_token: Optional[
            "capo_kinesis_analytics_v2.types.conditional_token.ConditionalToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_response.DeleteApplicationVpcConfigurationResponse":
        """<p>Removes a VPC configuration from a Managed Service for Apache Flink application.</p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            current_application_version_id (int, optional): <p>The current application version ID. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You can retrieve the application version ID using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            vpc_configuration_id (str): <p>The ID of the VPC configuration to delete.</p>
            conditional_token (str, optional): <p>A value you use to implement strong concurrency for application updates. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You get the application's current <code>ConditionalToken</code> using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_request.DeleteApplicationVpcConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_response.DeleteApplicationVpcConfigurationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_vpc_configuration

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_application_vpc_configuration.async_delete_application_vpc_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplicationVpcConfiguration")
        )
        input_: capo_kinesis_analytics_v2.types.delete_application_vpc_configuration_request.DeleteApplicationVpcConfigurationRequest = {
            "application_name": application_name,
            "vpc_configuration_id": vpc_configuration_id,
        }
        if current_application_version_id is not None:
            input_["current_application_version_id"] = current_application_version_id
        if conditional_token is not None:
            input_["conditional_token"] = conditional_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_snapshot(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        snapshot_creation_timestamp: "capo_kinesis_analytics_v2.types.timestamp.Timestamp",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.delete_snapshot_response.DeleteSnapshotResponse":
        """<p>Deletes an enhanced snapshot. Snapshots are not scoped to an application, so you can delete a snapshot independently of the application that it was created from.</p> <p>This operation is asynchronous. The response returns the snapshot ARN with the <code>DELETING</code> status. To track the progress of the operation, use <code>DescribeSnapshotOperation</code>.</p> <p>You can delete a snapshot in the <code>READY</code> or <code>FAILED</code> status. If a snapshot operation, such as an export, uses the snapshot, Managed Service for Apache Flink waits for that operation to finish before it deletes the snapshot. For a snapshot in any other status, <code>ResourceInUseException</code> is returned.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot to delete.</p>
            snapshot_creation_timestamp (datetime.datetime): <p>The creation timestamp of the enhanced snapshot to delete. Use the <code>DescribeSnapshot</code> operation to get this value.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.delete_snapshot_request.DeleteSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.delete_snapshot_response.DeleteSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.delete_snapshot.async_delete_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.delete_snapshot_request.DeleteSnapshotRequest = {
            "snapshot_name": snapshot_name,
            "snapshot_creation_timestamp": snapshot_creation_timestamp,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        include_additional_details: Optional[
            "capo_kinesis_analytics_v2.types.boolean_object.BooleanObject"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_application_response.DescribeApplicationResponse":
        """<p>Returns information about a specific Managed Service for Apache Flink application.</p> <p>If you want to retrieve a list of all applications in your account, use the <a>ListApplications</a> operation.</p>

        Args:
            application_name (str): <p>The name of the application.</p>
            include_additional_details (bool, optional): <p>Displays verbose information about a Managed Service for Apache Flink application, including the application's job plan.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_application_request.DescribeApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_application_response.DescribeApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application.async_describe_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplication")
        )
        input_: capo_kinesis_analytics_v2.types.describe_application_request.DescribeApplicationRequest = {
            "application_name": application_name
        }
        if include_additional_details is not None:
            input_["include_additional_details"] = include_additional_details

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_operation(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        operation_id: "capo_kinesis_analytics_v2.types.operation_id.OperationId",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_application_operation_response.DescribeApplicationOperationResponse":
        """<p>Provides a detailed description of a specified application operation. To see a list of all the operations of an application, invoke the <a>ListApplicationOperations</a> operation.</p> <note> <p>This operation is supported only for Managed Service for Apache Flink.</p> </note>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_application_operation_request.DescribeApplicationOperationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_application_operation_response.DescribeApplicationOperationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_operation

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_operation.async_describe_application_operation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationOperation")
        )
        input_: capo_kinesis_analytics_v2.types.describe_application_operation_request.DescribeApplicationOperationRequest = {
            "application_name": application_name,
            "operation_id": operation_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_snapshot(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_name.SnapshotName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_application_snapshot_response.DescribeApplicationSnapshotResponse":
        """<p>Returns information about a snapshot of application state data.</p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            snapshot_name (str): <p>The identifier of an application snapshot. You can retrieve this value using <a>ListApplicationSnapshots</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_application_snapshot_request.DescribeApplicationSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_application_snapshot_response.DescribeApplicationSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_snapshot.async_describe_application_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.describe_application_snapshot_request.DescribeApplicationSnapshotRequest = {
            "application_name": application_name,
            "snapshot_name": snapshot_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_version(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_application_version_response.DescribeApplicationVersionResponse":
        """<p>Provides a detailed description of a specified version of the application. To see a list of all the versions of an application, invoke the <a>ListApplicationVersions</a> operation.</p> <note> <p>This operation is supported only for Managed Service for Apache Flink.</p> </note>

        Args:
            application_name (str): <p>The name of the application for which you want to get the version description.</p>
            application_version_id (int): <p>The ID of the application version for which you want to get the description.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_application_version_request.DescribeApplicationVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_application_version_response.DescribeApplicationVersionResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_version

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_application_version.async_describe_application_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationVersion")
        )
        input_: capo_kinesis_analytics_v2.types.describe_application_version_request.DescribeApplicationVersionRequest = {
            "application_name": application_name,
            "application_version_id": application_version_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_snapshot(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_snapshot_response.DescribeSnapshotResponse":
        """<p>Returns information about an enhanced snapshot. To see a list of the snapshots in your account, use <code>ListSnapshots</code>.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot. You can retrieve this value using <code>ListSnapshots</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_snapshot_request.DescribeSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_snapshot_response.DescribeSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_snapshot.async_describe_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.describe_snapshot_request.DescribeSnapshotRequest = {
            "snapshot_name": snapshot_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_snapshot_operation(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        snapshot_operation_id: "capo_kinesis_analytics_v2.types.snapshot_operation_id.SnapshotOperationId",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.describe_snapshot_operation_response.DescribeSnapshotOperationResponse":
        """<p>Provides a detailed description of a specified operation that was performed on an enhanced snapshot. To see a list of the operations of a snapshot, use <code>ListSnapshotOperations</code>.</p> <p>Snapshot operations are available for 90 days after they are created.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot.</p>
            snapshot_operation_id (str): <p>The ID of the snapshot operation. You can retrieve this value using <code>ListSnapshotOperations</code>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.describe_snapshot_operation_request.DescribeSnapshotOperationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.describe_snapshot_operation_response.DescribeSnapshotOperationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_snapshot_operation

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.describe_snapshot_operation.async_describe_snapshot_operation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSnapshotOperation")
        )
        input_: capo_kinesis_analytics_v2.types.describe_snapshot_operation_request.DescribeSnapshotOperationRequest = {
            "snapshot_name": snapshot_name,
            "snapshot_operation_id": snapshot_operation_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def discover_input_schema(
        self,
        *,
        service_execution_role: "capo_kinesis_analytics_v2.types.role_arn.RoleARN",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        resource_arn: Optional[
            "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
        ] = None,
        input_starting_position_configuration: Optional[
            "capo_kinesis_analytics_v2.types.input_starting_position_configuration.InputStartingPositionConfiguration"
        ] = None,
        s3_configuration: Optional[
            "capo_kinesis_analytics_v2.types.s3_configuration.S3Configuration"
        ] = None,
        input_processing_configuration: Optional[
            "capo_kinesis_analytics_v2.types.input_processing_configuration.InputProcessingConfiguration"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.discover_input_schema_response.DiscoverInputSchemaResponse":
        """<p>Infers a schema for a SQL-based Kinesis Data Analytics application by evaluating sample records on the specified streaming source (Kinesis data stream or Kinesis Data Firehose delivery stream) or Amazon S3 object. In the response, the operation returns the inferred schema and also the sample records that the operation used to infer the schema.</p> <p> You can use the inferred schema when configuring a streaming source for your application. When you create an application using the Kinesis Data Analytics console, the console uses this operation to infer a schema and show it in the console user interface. </p>

        Args:
            resource_arn (str, optional): <p>The Amazon Resource Name (ARN) of the streaming source.</p>
            service_execution_role (str): <p>The ARN of the role that is used to access the streaming source.</p>
            input_starting_position_configuration (capo_kinesis_analytics_v2.types.input_starting_position_configuration.InputStartingPositionConfiguration, optional): <p>The point at which you want Kinesis Data Analytics to start reading records from the specified streaming source for discovery purposes.</p>
            s3_configuration (capo_kinesis_analytics_v2.types.s3_configuration.S3Configuration, optional): <p>Specify this parameter to discover a schema from data in an Amazon S3 object.</p>
            input_processing_configuration (capo_kinesis_analytics_v2.types.input_processing_configuration.InputProcessingConfiguration, optional): <p>The <a>InputProcessingConfiguration</a> to use to preprocess the records before discovering the schema of the records.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_provisioned_throughput_exceeded_exception.ResourceProvisionedThroughputExceededException: <p>Discovery failed to get a record from the streaming source because of the Kinesis Streams <code>ProvisionedThroughputExceededException</code>. For more information, see <a href="http://docs.aws.amazon.com/kinesis/latest/APIReference/API_GetRecords.html">GetRecords</a> in the Amazon Kinesis Streams API Reference.</p>
            capo_kinesis_analytics_v2.errors.service_unavailable_exception.ServiceUnavailableException: <p>The service cannot complete the request.</p>
            capo_kinesis_analytics_v2.errors.unable_to_detect_schema_exception.UnableToDetectSchemaException: <p>The data format is not valid. Kinesis Data Analytics cannot detect the schema for the given streaming source.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.discover_input_schema_request.DiscoverInputSchemaRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.discover_input_schema_response.DiscoverInputSchemaResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.discover_input_schema

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.discover_input_schema.async_discover_input_schema(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DiscoverInputSchema")
        )
        input_: capo_kinesis_analytics_v2.types.discover_input_schema_request.DiscoverInputSchemaRequest = {
            "service_execution_role": service_execution_role
        }
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if input_starting_position_configuration is not None:
            input_["input_starting_position_configuration"] = (
                input_starting_position_configuration
            )
        if s3_configuration is not None:
            input_["s3_configuration"] = s3_configuration
        if input_processing_configuration is not None:
            input_["input_processing_configuration"] = input_processing_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def export_snapshot(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        export_destination_configuration: "capo_kinesis_analytics_v2.types.export_destination_configuration.ExportDestinationConfiguration",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.export_snapshot_response.ExportSnapshotResponse":
        """<p>Exports the data of an enhanced snapshot to an Amazon S3 location. Managed Service for Apache Flink assumes the IAM role that you specify in <code>ExportDestinationConfiguration</code> to write the snapshot data. The snapshot must be in the <code>READY</code> status.</p> <p>This operation is asynchronous. To track the progress of the export, use <code>DescribeSnapshotOperation</code>.</p> <p>A snapshot can have only one export in progress at a time. If an export of the snapshot is already in progress, <code>LimitExceededException</code> is returned.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html">Import and export</a>.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot to export.</p>
            export_destination_configuration (capo_kinesis_analytics_v2.types.export_destination_configuration.ExportDestinationConfiguration): <p>Describes the location, IAM role, and encryption configuration of the export destination.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.export_snapshot_request.ExportSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.export_snapshot_response.ExportSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.export_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.export_snapshot.async_export_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExportSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.export_snapshot_request.ExportSnapshotRequest = {
            "snapshot_name": snapshot_name,
            "export_destination_configuration": export_destination_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def import_snapshot(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        import_source_configuration: "capo_kinesis_analytics_v2.types.import_source_configuration.ImportSourceConfiguration",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        destination_encryption_configuration: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_encryption_configuration.SnapshotEncryptionConfiguration"
        ] = None,
        snapshot_description: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_v2_description.SnapshotV2Description"
        ] = None,
        snapshot_format: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_format.SnapshotFormat"
        ] = None,
        tags: Optional["capo_kinesis_analytics_v2.types.tags.Tags"] = None,
    ) -> "capo_kinesis_analytics_v2.types.import_snapshot_response.ImportSnapshotResponse":
        """<p>Imports an Apache Flink savepoint from an Amazon S3 location as an enhanced snapshot. Managed Service for Apache Flink assumes the IAM role that you specify in <code>ImportSourceConfiguration</code> to read the savepoint data.</p> <p>This operation is asynchronous. The response returns the snapshot ARN with the <code>CREATING</code> status. To track the progress of the import, use <code>DescribeSnapshotOperation</code>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/managed-flink/latest/java/snapshots-import-export.html">Import and export</a>.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot. The name must be unique among the snapshots in your account and Region. You can't reuse the name of an existing snapshot, including a snapshot in the <code>FAILED</code> status, until you delete that snapshot. Names that begin with <code>SYSTEMSNAPSHOT</code> are reserved.</p>
            import_source_configuration (capo_kinesis_analytics_v2.types.import_source_configuration.ImportSourceConfiguration): <p>Describes the location, IAM role, and encryption configuration of the savepoint data to import.</p>
            destination_encryption_configuration (capo_kinesis_analytics_v2.types.snapshot_encryption_configuration.SnapshotEncryptionConfiguration, optional): <p>The encryption configuration of the imported snapshot. If you don't specify this parameter, the snapshot is encrypted using a key of type <code>AWS_OWNED_KEY</code>. If you specify a KMS key, you must specify the key ARN.</p>
            snapshot_description (str, optional): <p>A summary description of the snapshot.</p>
            snapshot_format (capo_kinesis_analytics_v2.types.snapshot_format.SnapshotFormat, optional): <p>The format of the snapshot being imported.</p>
            tags (list[capo_kinesis_analytics_v2.types.tag.Tag], optional): <p>A list of one or more tags to assign to the snapshot. A tag is a key-value pair that identifies a snapshot. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException: <p>Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.import_snapshot_request.ImportSnapshotRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.import_snapshot_response.ImportSnapshotResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.import_snapshot

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.import_snapshot.async_import_snapshot(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ImportSnapshot")
        )
        input_: capo_kinesis_analytics_v2.types.import_snapshot_request.ImportSnapshotRequest = {
            "snapshot_name": snapshot_name,
            "import_source_configuration": import_source_configuration,
        }
        if destination_encryption_configuration is not None:
            input_["destination_encryption_configuration"] = (
                destination_encryption_configuration
            )
        if snapshot_description is not None:
            input_["snapshot_description"] = snapshot_description
        if snapshot_format is not None:
            input_["snapshot_format"] = snapshot_format
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_application_operations(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_application_operations_input_limit.ListApplicationOperationsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
        operation: Optional[
            "capo_kinesis_analytics_v2.types.operation.Operation"
        ] = None,
        operation_status: Optional[
            "capo_kinesis_analytics_v2.types.operation_status.OperationStatus"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_application_operations_response.ListApplicationOperationsResponse":
        """<p>Lists all the operations performed for the specified application such as UpdateApplication, StartApplication etc. The response also includes a summary of the operation.</p> <p>To get the complete description of a specific operation, invoke the <a>DescribeApplicationOperation</a> operation.</p> <note> <p>This operation is supported only for Managed Service for Apache Flink.</p> </note>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_application_operations_request.ListApplicationOperationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_application_operations_response.ListApplicationOperationsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_operations

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_operations.async_list_application_operations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationOperations")
        )
        input_: capo_kinesis_analytics_v2.types.list_application_operations_request.ListApplicationOperationsRequest = {
            "application_name": application_name
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if operation is not None:
            input_["operation"] = operation
        if operation_status is not None:
            input_["operation_status"] = operation_status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_application_operations(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_application_operations_input_limit.ListApplicationOperationsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
        operation: Optional[
            "capo_kinesis_analytics_v2.types.operation.Operation"
        ] = None,
        operation_status: Optional[
            "capo_kinesis_analytics_v2.types.operation_status.OperationStatus"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.application_operation_info.ApplicationOperationInfo]":
        _token = next_token
        while True:
            _response = await self.list_application_operations(
                config_overrides=config_overrides,
                application_name=application_name,
                limit=limit,
                next_token=_token,
                operation=operation,
                operation_status=operation_status,
            )
            _page = _resolve_path(_response, ("application_operation_info_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_applications(
        self,
        *,
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_applications_input_limit.ListApplicationsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_applications_response.ListApplicationsResponse":
        """<p>Returns a list of Managed Service for Apache Flink applications in your account. For each application, the response includes the application name, Amazon Resource Name (ARN), and status. </p> <p>If you want detailed information about a specific application, use <a>DescribeApplication</a>.</p>

        Args:
            limit (int, optional): <p>The maximum number of applications to list.</p>
            next_token (str, optional): <p>If a previous command returned a pagination token, pass it into this value to retrieve the next set of results. For more information about pagination, see <a href="https://docs.aws.amazon.com/cli/latest/userguide/pagination.html">Using the Amazon Command Line Interface's Pagination Options</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_applications_request.ListApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_applications_response.ListApplicationsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_applications

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_applications.async_list_applications(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplications")
        )
        input_: capo_kinesis_analytics_v2.types.list_applications_request.ListApplicationsRequest = {}
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_applications(
        self,
        *,
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_applications_input_limit.ListApplicationsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.application_summary.ApplicationSummary]":
        _token = next_token
        while True:
            _response = await self.list_applications(
                config_overrides=config_overrides,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("application_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_application_snapshots(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshots_input_limit.ListSnapshotsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_application_snapshots_response.ListApplicationSnapshotsResponse":
        """<p>Lists information about the current application snapshots.</p>

        Args:
            application_name (str): <p>The name of an existing application.</p>
            limit (int, optional): <p>The maximum number of application snapshots to list.</p>
            next_token (str, optional): <p>Use this parameter if you receive a <code>NextToken</code> response in a previous request that indicates that there is more output available. Set it to the value of the previous call's <code>NextToken</code> response to indicate where the output should continue from. </p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_application_snapshots_request.ListApplicationSnapshotsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_application_snapshots_response.ListApplicationSnapshotsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_snapshots

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_snapshots.async_list_application_snapshots(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationSnapshots")
        )
        input_: capo_kinesis_analytics_v2.types.list_application_snapshots_request.ListApplicationSnapshotsRequest = {
            "application_name": application_name
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_application_snapshots(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshots_input_limit.ListSnapshotsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.snapshot_details.SnapshotDetails]":
        _token = next_token
        while True:
            _response = await self.list_application_snapshots(
                config_overrides=config_overrides,
                application_name=application_name,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("snapshot_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_application_versions(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_application_versions_input_limit.ListApplicationVersionsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_application_versions_response.ListApplicationVersionsResponse":
        """<p>Lists all the versions for the specified application, including versions that were rolled back. The response also includes a summary of the configuration associated with each version.</p> <p>To get the complete description of a specific application version, invoke the <a>DescribeApplicationVersion</a> operation.</p> <note> <p>This operation is supported only for Managed Service for Apache Flink.</p> </note>

        Args:
            application_name (str): <p>The name of the application for which you want to list all versions.</p>
            limit (int, optional): <p>The maximum number of versions to list in this invocation of the operation.</p>
            next_token (str, optional): <p>If a previous invocation of this operation returned a pagination token, pass it into this value to retrieve the next set of results. For more information about pagination, see <a href="https://docs.aws.amazon.com/cli/latest/userguide/pagination.html">Using the Amazon Command Line Interface's Pagination Options</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_application_versions_request.ListApplicationVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_application_versions_response.ListApplicationVersionsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_versions

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_application_versions.async_list_application_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationVersions")
        )
        input_: capo_kinesis_analytics_v2.types.list_application_versions_request.ListApplicationVersionsRequest = {
            "application_name": application_name
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_application_versions(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_application_versions_input_limit.ListApplicationVersionsInputLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.application_version_summary.ApplicationVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_application_versions(
                config_overrides=config_overrides,
                application_name=application_name,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("application_version_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_snapshot_operations(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        snapshot_operation: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_operation.SnapshotOperation"
        ] = None,
        snapshot_operation_status: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_operation_status.SnapshotOperationStatus"
        ] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshot_operations_limit.ListSnapshotOperationsLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_snapshot_operations_response.ListSnapshotOperationsResponse":
        """<p>Lists the operations that were performed on the specified enhanced snapshot, such as <code>CreateSnapshot</code>, <code>ImportSnapshot</code>, and <code>ExportSnapshot</code>. The response includes a summary of each operation.</p> <p>You can specify only one of the <code>SnapshotOperation</code> or <code>SnapshotOperationStatus</code> filters in a request. If you specify both, <code>InvalidArgumentException</code> is returned.</p> <p>To get the complete description of a specific operation, use <code>DescribeSnapshotOperation</code>. Snapshot operations are available for 90 days after they are created.</p>

        Args:
            snapshot_name (str): <p>The name of the enhanced snapshot.</p>
            snapshot_operation (capo_kinesis_analytics_v2.types.snapshot_operation.SnapshotOperation, optional): <p>Use this parameter to list only the operations of the specified type.</p>
            snapshot_operation_status (capo_kinesis_analytics_v2.types.snapshot_operation_status.SnapshotOperationStatus, optional): <p>Use this parameter to list only the operations with the specified status.</p>
            limit (int, optional): <p>The maximum number of snapshot operations to list.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_snapshot_operations_request.ListSnapshotOperationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_snapshot_operations_response.ListSnapshotOperationsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_snapshot_operations

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_snapshot_operations.async_list_snapshot_operations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSnapshotOperations")
        )
        input_: capo_kinesis_analytics_v2.types.list_snapshot_operations_request.ListSnapshotOperationsRequest = {
            "snapshot_name": snapshot_name
        }
        if snapshot_operation is not None:
            input_["snapshot_operation"] = snapshot_operation
        if snapshot_operation_status is not None:
            input_["snapshot_operation_status"] = snapshot_operation_status
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_snapshot_operations(
        self,
        *,
        snapshot_name: "capo_kinesis_analytics_v2.types.snapshot_v2_name.SnapshotV2Name",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        snapshot_operation: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_operation.SnapshotOperation"
        ] = None,
        snapshot_operation_status: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_operation_status.SnapshotOperationStatus"
        ] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshot_operations_limit.ListSnapshotOperationsLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.snapshot_operation_info.SnapshotOperationInfo]":
        _token = next_token
        while True:
            _response = await self.list_snapshot_operations(
                config_overrides=config_overrides,
                snapshot_name=snapshot_name,
                snapshot_operation=snapshot_operation,
                snapshot_operation_status=snapshot_operation_status,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("snapshot_operation_info_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_snapshots(
        self,
        *,
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        source_application_name: Optional[
            "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
        ] = None,
        snapshot_initiator: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_initiator.SnapshotInitiator"
        ] = None,
        snapshot_initiator_operation: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_initiator_operation.SnapshotInitiatorOperation"
        ] = None,
        snapshot_status: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_status.SnapshotStatus"
        ] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshots_limit.ListSnapshotsLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> (
        "capo_kinesis_analytics_v2.types.list_snapshots_response.ListSnapshotsResponse"
    ):
        """<p>Lists the enhanced snapshots in your account. Snapshots are not scoped to an application. To list the snapshots that were created from a specific application, use the <code>SourceApplicationName</code> parameter.</p> <p>You can specify only one of the following filters in a request: <code>SourceApplicationName</code>, <code>SnapshotInitiator</code>, <code>SnapshotInitiatorOperation</code>, or <code>SnapshotStatus</code>. If you specify more than one filter, <code>InvalidArgumentException</code> is returned.</p> <p>The results are sorted in descending order of snapshot creation timestamp. To get detailed information about a specific snapshot, use <code>DescribeSnapshot</code>.</p>

        Args:
            snapshot_initiator (capo_kinesis_analytics_v2.types.snapshot_initiator.SnapshotInitiator, optional): <p>Use this parameter to list only the snapshots with the specified initiator.</p>
            snapshot_initiator_operation (capo_kinesis_analytics_v2.types.snapshot_initiator_operation.SnapshotInitiatorOperation, optional): <p>Use this parameter to list only the snapshots that were created by the specified operation.</p>
            snapshot_status (capo_kinesis_analytics_v2.types.snapshot_status.SnapshotStatus, optional): <p>Use this parameter to list only the snapshots with the specified status.</p>
            limit (int, optional): <p>The maximum number of snapshots to list.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_snapshots_request.ListSnapshotsRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_snapshots_response.ListSnapshotsResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_snapshots

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_snapshots.async_list_snapshots(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSnapshots")
        )
        input_: capo_kinesis_analytics_v2.types.list_snapshots_request.ListSnapshotsRequest = {}
        if source_application_name is not None:
            input_["source_application_name"] = source_application_name
        if snapshot_initiator is not None:
            input_["snapshot_initiator"] = snapshot_initiator
        if snapshot_initiator_operation is not None:
            input_["snapshot_initiator_operation"] = snapshot_initiator_operation
        if snapshot_status is not None:
            input_["snapshot_status"] = snapshot_status
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_snapshots(
        self,
        *,
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        source_application_name: Optional[
            "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
        ] = None,
        snapshot_initiator: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_initiator.SnapshotInitiator"
        ] = None,
        snapshot_initiator_operation: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_initiator_operation.SnapshotInitiatorOperation"
        ] = None,
        snapshot_status: Optional[
            "capo_kinesis_analytics_v2.types.snapshot_status.SnapshotStatus"
        ] = None,
        limit: Optional[
            "capo_kinesis_analytics_v2.types.list_snapshots_limit.ListSnapshotsLimit"
        ] = None,
        next_token: Optional[
            "capo_kinesis_analytics_v2.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_kinesis_analytics_v2.types.snapshot_info.SnapshotInfo]":
        _token = next_token
        while True:
            _response = await self.list_snapshots(
                config_overrides=config_overrides,
                source_application_name=source_application_name,
                snapshot_initiator=snapshot_initiator,
                snapshot_initiator_operation=snapshot_initiator_operation,
                snapshot_status=snapshot_status,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("snapshot_info_list",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_kinesis_analytics_v2.types.kinesis_analytics_arn.KinesisAnalyticsARN",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Retrieves the list of key-value tags assigned to the application. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>

        Args:
            resource_arn (str): <p>The ARN of the application for which to retrieve tags.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_kinesis_analytics_v2.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rollback_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        current_application_version_id: "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.rollback_application_response.RollbackApplicationResponse":
        """<p>Reverts the application to the previous running version. You can roll back an application if you suspect it is stuck in a transient status or in the running status. </p> <p>You can roll back an application only if it is in the <code>UPDATING</code>, <code>AUTOSCALING</code>, or <code>RUNNING</code> statuses.</p> <p>When you rollback an application, it loads state data from the last successful snapshot. If the application has no snapshots, Managed Service for Apache Flink rejects the rollback request.</p>

        Args:
            application_name (str): <p>The name of the application.</p>
            current_application_version_id (int): <p>The current application version ID. You can retrieve the application version ID using <a>DescribeApplication</a>.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.rollback_application_request.RollbackApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.rollback_application_response.RollbackApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.rollback_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.rollback_application.async_rollback_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RollbackApplication")
        )
        input_: capo_kinesis_analytics_v2.types.rollback_application_request.RollbackApplicationRequest = {
            "application_name": application_name,
            "current_application_version_id": current_application_version_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        run_configuration: Optional[
            "capo_kinesis_analytics_v2.types.run_configuration.RunConfiguration"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.start_application_response.StartApplicationResponse":
        """<p>Starts the specified Managed Service for Apache Flink application. After creating an application, you must exclusively call this operation to start your application.</p>

        Args:
            application_name (str): <p>The name of the application.</p>
            run_configuration (capo_kinesis_analytics_v2.types.run_configuration.RunConfiguration, optional): <p>Identifies the run configuration (start parameters) of a Managed Service for Apache Flink application.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.start_application_request.StartApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.start_application_response.StartApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.start_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.start_application.async_start_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartApplication")
        )
        input_: capo_kinesis_analytics_v2.types.start_application_request.StartApplicationRequest = {
            "application_name": application_name
        }
        if run_configuration is not None:
            input_["run_configuration"] = run_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        force: Optional[
            "capo_kinesis_analytics_v2.types.boolean_object.BooleanObject"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.stop_application_response.StopApplicationResponse":
        """<p>Stops the application from processing data. You can stop an application only if it is in the running status, unless you set the <code>Force</code> parameter to <code>true</code>.</p> <p>You can use the <a>DescribeApplication</a> operation to find the application status. </p> <p>Managed Service for Apache Flink takes a snapshot when the application is stopped, unless <code>Force</code> is set to <code>true</code>.</p>

        Args:
            application_name (str): <p>The name of the running application to stop.</p>
            force (bool, optional): <p>Set to <code>true</code> to force the application to stop. If you set <code>Force</code> to <code>true</code>, Managed Service for Apache Flink stops the application without taking a snapshot. </p> <note> <p>Force-stopping your application may lead to data loss or duplication. To prevent data loss or duplicate processing of data during application restarts, we recommend you to take frequent snapshots of your application.</p> </note> <p>You can only force stop a Managed Service for Apache Flink application. You can't force stop a SQL-based Kinesis Data Analytics application.</p> <p>The application must be in the <code>STARTING</code>, <code>UPDATING</code>, <code>STOPPING</code>, <code>AUTOSCALING</code>, or <code>RUNNING</code> status. </p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.stop_application_request.StopApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.stop_application_response.StopApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.stop_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.stop_application.async_stop_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopApplication")
        )
        input_: capo_kinesis_analytics_v2.types.stop_application_request.StopApplicationRequest = {
            "application_name": application_name
        }
        if force is not None:
            input_["force"] = force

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
        resource_arn: "capo_kinesis_analytics_v2.types.kinesis_analytics_arn.KinesisAnalyticsARN",
        tags: "capo_kinesis_analytics_v2.types.tags.Tags",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.tag_resource_response.TagResourceResponse":
        """<p>Adds one or more key-value tags to a Managed Service for Apache Flink application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>

        Args:
            resource_arn (str): <p>The ARN of the application to assign the tags.</p>
            tags (list[capo_kinesis_analytics_v2.types.tag.Tag]): <p>The key-value tags to assign to the application.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException: <p>Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.tag_resource

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_kinesis_analytics_v2.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_kinesis_analytics_v2.types.kinesis_analytics_arn.KinesisAnalyticsARN",
        tag_keys: "capo_kinesis_analytics_v2.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> (
        "capo_kinesis_analytics_v2.types.untag_resource_response.UntagResourceResponse"
    ):
        """<p>Removes one or more tags from a Managed Service for Apache Flink application. For more information, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/how-tagging.html">Using Tagging</a>.</p>

        Args:
            resource_arn (str): <p>The ARN of the Managed Service for Apache Flink application from which to remove the tags.</p>
            tag_keys (list[str]): <p>A list of keys of tags to remove from the specified application.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.too_many_tags_exception.TooManyTagsException: <p>Application created with too many tags, or too many tags added to an application. Note that the maximum number of application tags includes system tags. The maximum number of user-defined application tags is 50.</p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.untag_resource

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_kinesis_analytics_v2.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_application(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
        current_application_version_id: Optional[
            "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
        ] = None,
        application_configuration_update: Optional[
            "capo_kinesis_analytics_v2.types.application_configuration_update.ApplicationConfigurationUpdate"
        ] = None,
        service_execution_role_update: Optional[
            "capo_kinesis_analytics_v2.types.role_arn.RoleARN"
        ] = None,
        run_configuration_update: Optional[
            "capo_kinesis_analytics_v2.types.run_configuration_update.RunConfigurationUpdate"
        ] = None,
        cloud_watch_logging_option_updates: Optional[
            "capo_kinesis_analytics_v2.types.cloud_watch_logging_option_updates.CloudWatchLoggingOptionUpdates"
        ] = None,
        conditional_token: Optional[
            "capo_kinesis_analytics_v2.types.conditional_token.ConditionalToken"
        ] = None,
        runtime_environment_update: Optional[
            "capo_kinesis_analytics_v2.types.runtime_environment.RuntimeEnvironment"
        ] = None,
    ) -> "capo_kinesis_analytics_v2.types.update_application_response.UpdateApplicationResponse":
        """<p>Updates an existing Managed Service for Apache Flink application. Using this operation, you can update application code, input configuration, and output configuration. </p> <p>Managed Service for Apache Flink updates the <code>ApplicationVersionId</code> each time you update your application. </p>

        Args:
            application_name (str): <p>The name of the application to update.</p>
            current_application_version_id (int, optional): <p>The current application version ID. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>.You can retrieve the application version ID using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            application_configuration_update (capo_kinesis_analytics_v2.types.application_configuration_update.ApplicationConfigurationUpdate, optional): <p>Describes application configuration updates.</p>
            service_execution_role_update (str, optional): <p>Describes updates to the service execution role.</p>
            run_configuration_update (capo_kinesis_analytics_v2.types.run_configuration_update.RunConfigurationUpdate, optional): <p>Describes updates to the application's starting parameters.</p>
            cloud_watch_logging_option_updates (list[capo_kinesis_analytics_v2.types.cloud_watch_logging_option_update.CloudWatchLoggingOptionUpdate], optional): <p>Describes application Amazon CloudWatch logging option updates. You can only update existing CloudWatch logging options with this action. To add a new CloudWatch logging option, use <a>AddApplicationCloudWatchLoggingOption</a>.</p>
            conditional_token (str, optional): <p>A value you use to implement strong concurrency for application updates. You must provide the <code>CurrentApplicationVersionId</code> or the <code>ConditionalToken</code>. You get the application's current <code>ConditionalToken</code> using <a>DescribeApplication</a>. For better concurrency support, use the <code>ConditionalToken</code> parameter instead of <code>CurrentApplicationVersionId</code>.</p>
            runtime_environment_update (capo_kinesis_analytics_v2.types.runtime_environment.RuntimeEnvironment, optional): <p>Updates the Managed Service for Apache Flink runtime environment used to run your code. To avoid issues you must:</p> <ul> <li> <p>Ensure your new jar and dependencies are compatible with the new runtime selected.</p> </li> <li> <p>Ensure your new code's state is compatible with the snapshot from which your application will start</p> </li> </ul>

        Raises:
            capo_kinesis_analytics_v2.errors.code_validation_exception.CodeValidationException: <p>The user-provided application code (query) is not valid. This can be a simple syntax error.</p>
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_application_configuration_exception.InvalidApplicationConfigurationException: <p>The user-provided application configuration is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.invalid_request_exception.InvalidRequestException: <p>The request JSON is not valid for the operation.</p>
            capo_kinesis_analytics_v2.errors.limit_exceeded_exception.LimitExceededException: <p>The number of allowed resources has been exceeded.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.update_application_request.UpdateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.update_application_response.UpdateApplicationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.update_application

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.update_application.async_update_application(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApplication")
        )
        input_: capo_kinesis_analytics_v2.types.update_application_request.UpdateApplicationRequest = {
            "application_name": application_name
        }
        if current_application_version_id is not None:
            input_["current_application_version_id"] = current_application_version_id
        if application_configuration_update is not None:
            input_["application_configuration_update"] = (
                application_configuration_update
            )
        if service_execution_role_update is not None:
            input_["service_execution_role_update"] = service_execution_role_update
        if run_configuration_update is not None:
            input_["run_configuration_update"] = run_configuration_update
        if cloud_watch_logging_option_updates is not None:
            input_["cloud_watch_logging_option_updates"] = (
                cloud_watch_logging_option_updates
            )
        if conditional_token is not None:
            input_["conditional_token"] = conditional_token
        if runtime_environment_update is not None:
            input_["runtime_environment_update"] = runtime_environment_update

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_application_maintenance_configuration(
        self,
        *,
        application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName",
        application_maintenance_configuration_update: "capo_kinesis_analytics_v2.types.application_maintenance_configuration_update.ApplicationMaintenanceConfigurationUpdate",
        config_overrides: Optional[AsyncKinesisAnalyticsV2ClientConfig] = None,
    ) -> "capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_response.UpdateApplicationMaintenanceConfigurationResponse":
        """<p>Updates the maintenance configuration of the Managed Service for Apache Flink application. </p> <p>You can invoke this operation on an application that is in one of the two following states: <code>READY</code> or <code>RUNNING</code>. If you invoke it when the application is in a state other than these two states, it throws a <code>ResourceInUseException</code>. The service makes use of the updated configuration the next time it schedules maintenance for the application. If you invoke this operation after the service schedules maintenance, the service will apply the configuration update the next time it schedules maintenance for the application. This means that you might not see the maintenance configuration update applied to the maintenance process that follows a successful invocation of this operation, but to the following maintenance process instead.</p> <p>To see the current maintenance configuration of your application, invoke the <a>DescribeApplication</a> operation.</p> <p>For information about application maintenance, see <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/java/maintenance.html">Managed Service for Apache Flink for Apache Flink Maintenance</a>.</p> <note> <p>This operation is supported only for Managed Service for Apache Flink.</p> </note>

        Args:
            application_name (str): <p>The name of the application for which you want to update the maintenance configuration.</p>
            application_maintenance_configuration_update (capo_kinesis_analytics_v2.types.application_maintenance_configuration_update.ApplicationMaintenanceConfigurationUpdate): <p>Describes the application maintenance configuration update.</p>

        Raises:
            capo_kinesis_analytics_v2.errors.concurrent_modification_exception.ConcurrentModificationException: <p>Exception thrown as a result of concurrent modifications to an application or snapshot. This error can be the result of attempting to modify an application without using the current application ID.</p>
            capo_kinesis_analytics_v2.errors.invalid_argument_exception.InvalidArgumentException: <p>The specified input parameter value is not valid.</p>
            capo_kinesis_analytics_v2.errors.resource_in_use_exception.ResourceInUseException: <p>The application or snapshot is not available for this operation.</p>
            capo_kinesis_analytics_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified application, snapshot, or snapshot operation can't be found.</p>
            capo_kinesis_analytics_v2.errors.unsupported_operation_exception.UnsupportedOperationException: <p>The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation. </p>
            capo_kinesis_analytics_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_request.UpdateApplicationMaintenanceConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_response.UpdateApplicationMaintenanceConfigurationResponse"
        ]:
            import capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.update_application_maintenance_configuration

            (
                output,
                http_response,
            ) = await capo_kinesis_analytics_v2._operations.kinesis_analytics_20180523.update_application_maintenance_configuration.async_update_application_maintenance_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateApplicationMaintenanceConfiguration"),
        )
        input_: capo_kinesis_analytics_v2.types.update_application_maintenance_configuration_request.UpdateApplicationMaintenanceConfigurationRequest = {
            "application_name": application_name,
            "application_maintenance_configuration_update": application_maintenance_configuration_update,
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
