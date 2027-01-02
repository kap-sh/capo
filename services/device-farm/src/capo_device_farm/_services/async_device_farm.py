"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceFarm_20150623``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_device_farm._auth._signers
import capo_device_farm._auth._sigv4
from capo_device_farm._auth._identity import Credentials
from capo_device_farm._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_device_farm._auth._zapros_handler import AuthMiddleware
from capo_device_farm._pagination import resolve_path as _resolve_path
from capo_device_farm._services._aws_config import aaws_config
from capo_device_farm._services._pipeline import (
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
    import capo_device_farm.types.amazon_resource_name
    import capo_device_farm.types.amazon_role_resource_name
    import capo_device_farm.types.artifact
    import capo_device_farm.types.artifact_category
    import capo_device_farm.types.boolean
    import capo_device_farm.types.content_type
    import capo_device_farm.types.create_device_pool_request
    import capo_device_farm.types.create_device_pool_result
    import capo_device_farm.types.create_instance_profile_request
    import capo_device_farm.types.create_instance_profile_result
    import capo_device_farm.types.create_network_profile_request
    import capo_device_farm.types.create_network_profile_result
    import capo_device_farm.types.create_project_request
    import capo_device_farm.types.create_project_result
    import capo_device_farm.types.create_remote_access_session_configuration
    import capo_device_farm.types.create_remote_access_session_request
    import capo_device_farm.types.create_remote_access_session_result
    import capo_device_farm.types.create_test_grid_project_request
    import capo_device_farm.types.create_test_grid_project_result
    import capo_device_farm.types.create_test_grid_url_request
    import capo_device_farm.types.create_test_grid_url_result
    import capo_device_farm.types.create_upload_request
    import capo_device_farm.types.create_upload_result
    import capo_device_farm.types.create_vpce_configuration_request
    import capo_device_farm.types.create_vpce_configuration_result
    import capo_device_farm.types.date_time
    import capo_device_farm.types.delete_device_pool_request
    import capo_device_farm.types.delete_device_pool_result
    import capo_device_farm.types.delete_instance_profile_request
    import capo_device_farm.types.delete_instance_profile_result
    import capo_device_farm.types.delete_network_profile_request
    import capo_device_farm.types.delete_network_profile_result
    import capo_device_farm.types.delete_project_request
    import capo_device_farm.types.delete_project_result
    import capo_device_farm.types.delete_remote_access_session_request
    import capo_device_farm.types.delete_remote_access_session_result
    import capo_device_farm.types.delete_run_request
    import capo_device_farm.types.delete_run_result
    import capo_device_farm.types.delete_test_grid_project_request
    import capo_device_farm.types.delete_test_grid_project_result
    import capo_device_farm.types.delete_upload_request
    import capo_device_farm.types.delete_upload_result
    import capo_device_farm.types.delete_vpce_configuration_request
    import capo_device_farm.types.delete_vpce_configuration_result
    import capo_device_farm.types.device
    import capo_device_farm.types.device_farm_arn
    import capo_device_farm.types.device_filters
    import capo_device_farm.types.device_pool
    import capo_device_farm.types.device_pool_type
    import capo_device_farm.types.device_selection_configuration
    import capo_device_farm.types.environment_variables
    import capo_device_farm.types.execution_configuration
    import capo_device_farm.types.execution_result
    import capo_device_farm.types.get_account_settings_request
    import capo_device_farm.types.get_account_settings_result
    import capo_device_farm.types.get_device_instance_request
    import capo_device_farm.types.get_device_instance_result
    import capo_device_farm.types.get_device_pool_compatibility_request
    import capo_device_farm.types.get_device_pool_compatibility_result
    import capo_device_farm.types.get_device_pool_request
    import capo_device_farm.types.get_device_pool_result
    import capo_device_farm.types.get_device_request
    import capo_device_farm.types.get_device_result
    import capo_device_farm.types.get_instance_profile_request
    import capo_device_farm.types.get_instance_profile_result
    import capo_device_farm.types.get_job_request
    import capo_device_farm.types.get_job_result
    import capo_device_farm.types.get_network_profile_request
    import capo_device_farm.types.get_network_profile_result
    import capo_device_farm.types.get_offering_status_request
    import capo_device_farm.types.get_offering_status_result
    import capo_device_farm.types.get_project_request
    import capo_device_farm.types.get_project_result
    import capo_device_farm.types.get_remote_access_session_request
    import capo_device_farm.types.get_remote_access_session_result
    import capo_device_farm.types.get_run_request
    import capo_device_farm.types.get_run_result
    import capo_device_farm.types.get_suite_request
    import capo_device_farm.types.get_suite_result
    import capo_device_farm.types.get_test_grid_project_request
    import capo_device_farm.types.get_test_grid_project_result
    import capo_device_farm.types.get_test_grid_session_request
    import capo_device_farm.types.get_test_grid_session_result
    import capo_device_farm.types.get_test_request
    import capo_device_farm.types.get_test_result
    import capo_device_farm.types.get_upload_request
    import capo_device_farm.types.get_upload_result
    import capo_device_farm.types.get_vpce_configuration_request
    import capo_device_farm.types.get_vpce_configuration_result
    import capo_device_farm.types.install_to_remote_access_session_request
    import capo_device_farm.types.install_to_remote_access_session_result
    import capo_device_farm.types.instance_labels
    import capo_device_farm.types.integer
    import capo_device_farm.types.interaction_mode
    import capo_device_farm.types.job
    import capo_device_farm.types.job_timeout_minutes
    import capo_device_farm.types.list_artifacts_request
    import capo_device_farm.types.list_artifacts_result
    import capo_device_farm.types.list_device_instances_request
    import capo_device_farm.types.list_device_instances_result
    import capo_device_farm.types.list_device_pools_request
    import capo_device_farm.types.list_device_pools_result
    import capo_device_farm.types.list_devices_request
    import capo_device_farm.types.list_devices_result
    import capo_device_farm.types.list_instance_profiles_request
    import capo_device_farm.types.list_instance_profiles_result
    import capo_device_farm.types.list_jobs_request
    import capo_device_farm.types.list_jobs_result
    import capo_device_farm.types.list_network_profiles_request
    import capo_device_farm.types.list_network_profiles_result
    import capo_device_farm.types.list_offering_promotions_request
    import capo_device_farm.types.list_offering_promotions_result
    import capo_device_farm.types.list_offering_transactions_request
    import capo_device_farm.types.list_offering_transactions_result
    import capo_device_farm.types.list_offerings_request
    import capo_device_farm.types.list_offerings_result
    import capo_device_farm.types.list_projects_request
    import capo_device_farm.types.list_projects_result
    import capo_device_farm.types.list_remote_access_sessions_request
    import capo_device_farm.types.list_remote_access_sessions_result
    import capo_device_farm.types.list_runs_request
    import capo_device_farm.types.list_runs_result
    import capo_device_farm.types.list_samples_request
    import capo_device_farm.types.list_samples_result
    import capo_device_farm.types.list_suites_request
    import capo_device_farm.types.list_suites_result
    import capo_device_farm.types.list_tags_for_resource_request
    import capo_device_farm.types.list_tags_for_resource_response
    import capo_device_farm.types.list_test_grid_projects_request
    import capo_device_farm.types.list_test_grid_projects_result
    import capo_device_farm.types.list_test_grid_session_actions_request
    import capo_device_farm.types.list_test_grid_session_actions_result
    import capo_device_farm.types.list_test_grid_session_artifacts_request
    import capo_device_farm.types.list_test_grid_session_artifacts_result
    import capo_device_farm.types.list_test_grid_sessions_request
    import capo_device_farm.types.list_test_grid_sessions_result
    import capo_device_farm.types.list_tests_request
    import capo_device_farm.types.list_tests_result
    import capo_device_farm.types.list_unique_problems_request
    import capo_device_farm.types.list_unique_problems_result
    import capo_device_farm.types.list_uploads_request
    import capo_device_farm.types.list_uploads_result
    import capo_device_farm.types.list_vpce_configurations_request
    import capo_device_farm.types.list_vpce_configurations_result
    import capo_device_farm.types.long
    import capo_device_farm.types.max_page_size
    import capo_device_farm.types.message
    import capo_device_farm.types.name
    import capo_device_farm.types.network_profile_type
    import capo_device_farm.types.offering
    import capo_device_farm.types.offering_identifier
    import capo_device_farm.types.offering_promotion_identifier
    import capo_device_farm.types.offering_transaction
    import capo_device_farm.types.package_ids
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.percent_integer
    import capo_device_farm.types.project
    import capo_device_farm.types.purchase_offering_request
    import capo_device_farm.types.purchase_offering_result
    import capo_device_farm.types.renew_offering_request
    import capo_device_farm.types.renew_offering_result
    import capo_device_farm.types.resource_description
    import capo_device_farm.types.resource_id
    import capo_device_farm.types.resource_name
    import capo_device_farm.types.rules
    import capo_device_farm.types.run
    import capo_device_farm.types.sample
    import capo_device_farm.types.schedule_run_configuration
    import capo_device_farm.types.schedule_run_request
    import capo_device_farm.types.schedule_run_result
    import capo_device_farm.types.schedule_run_test
    import capo_device_farm.types.service_dns_name
    import capo_device_farm.types.stop_job_request
    import capo_device_farm.types.stop_job_result
    import capo_device_farm.types.stop_remote_access_session_request
    import capo_device_farm.types.stop_remote_access_session_result
    import capo_device_farm.types.stop_run_request
    import capo_device_farm.types.stop_run_result
    import capo_device_farm.types.suite
    import capo_device_farm.types.tag_key_list
    import capo_device_farm.types.tag_list
    import capo_device_farm.types.tag_resource_request
    import capo_device_farm.types.tag_resource_response
    import capo_device_farm.types.test
    import capo_device_farm.types.test_grid_session_artifact_category
    import capo_device_farm.types.test_grid_session_status
    import capo_device_farm.types.test_grid_url_expires_in_seconds_input
    import capo_device_farm.types.test_grid_vpc_config
    import capo_device_farm.types.test_type
    import capo_device_farm.types.unique_problems
    import capo_device_farm.types.untag_resource_request
    import capo_device_farm.types.untag_resource_response
    import capo_device_farm.types.update_device_instance_request
    import capo_device_farm.types.update_device_instance_result
    import capo_device_farm.types.update_device_pool_request
    import capo_device_farm.types.update_device_pool_result
    import capo_device_farm.types.update_instance_profile_request
    import capo_device_farm.types.update_instance_profile_result
    import capo_device_farm.types.update_network_profile_request
    import capo_device_farm.types.update_network_profile_result
    import capo_device_farm.types.update_project_request
    import capo_device_farm.types.update_project_result
    import capo_device_farm.types.update_test_grid_project_request
    import capo_device_farm.types.update_test_grid_project_result
    import capo_device_farm.types.update_upload_request
    import capo_device_farm.types.update_upload_result
    import capo_device_farm.types.update_vpce_configuration_request
    import capo_device_farm.types.update_vpce_configuration_result
    import capo_device_farm.types.upload
    import capo_device_farm.types.upload_type
    import capo_device_farm.types.vpc_config
    import capo_device_farm.types.vpce_configuration_description
    import capo_device_farm.types.vpce_configuration_name
    import capo_device_farm.types.vpce_service_name


class AsyncDeviceFarmClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncDeviceFarmClient:
    """A client for the ``DeviceFarm`` service.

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
        self._config = AsyncDeviceFarmClientConfig(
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
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncDeviceFarmClientConfig = config_overrides or {}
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

    async def create_device_pool(
        self,
        *,
        project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        name: "capo_device_farm.types.name.Name",
        rules: "capo_device_farm.types.rules.Rules",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        max_devices: Optional["capo_device_farm.types.integer.Integer"] = None,
    ) -> "capo_device_farm.types.create_device_pool_result.CreateDevicePoolResult":
        """<p>Creates a device pool.</p>

        Args:
            project_arn (str): <p>The ARN of the project for the device pool.</p>
            name (str): <p>The device pool's name.</p>
            description (str, optional): <p>The device pool's description.</p>
            rules (list[capo_device_farm.types.rule.Rule]): <p>The device pool's rules.</p> <note> <p>A device pool contains either physical devices or virtual devices, but not both. If you define the pool with attribute rules and those rules do not include a <code>DEVICE_TYPE</code> rule, the pool contains only physical devices. If you define the pool by listing device ARNs, the pool contains the devices you list.</p> </note>
            max_devices (int, optional): <p>The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available and meet the criteria that you assign for the <code>rules</code> parameter. Depending on how many devices meet these constraints, your device pool might contain fewer devices than the value for this parameter.</p> <p>By specifying the maximum number of devices, you can control the costs that you incur by running tests.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a new device pool
            The following example creates a new device pool named MyDevicePool inside an existing project.

            >>> await client.create_device_pool(project_arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', name='MyDevicePool', description='My Android devices', rules=[])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_device_pool_request.CreateDevicePoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_device_pool_result.CreateDevicePoolResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_device_pool

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_device_pool.async_create_device_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDevicePool")
        )
        input_: capo_device_farm.types.create_device_pool_request.CreateDevicePoolRequest = {
            "project_arn": project_arn,
            "name": name,
            "rules": rules,
        }
        if description is not None:
            input_["description"] = description
        if max_devices is not None:
            input_["max_devices"] = max_devices

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_instance_profile(
        self,
        *,
        name: "capo_device_farm.types.name.Name",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        package_cleanup: Optional["capo_device_farm.types.boolean.Boolean"] = None,
        exclude_app_packages_from_cleanup: Optional[
            "capo_device_farm.types.package_ids.PackageIds"
        ] = None,
        reboot_after_use: Optional["capo_device_farm.types.boolean.Boolean"] = None,
    ) -> "capo_device_farm.types.create_instance_profile_result.CreateInstanceProfileResult":
        """<p>Creates a profile that can be applied to one or more private fleet device instances.</p>

        Args:
            name (str): <p>The name of your instance profile.</p>
            description (str, optional): <p>The description of your instance profile.</p>
            package_cleanup (bool, optional): <p>When set to <code>true</code>, Device Farm removes app packages after a test run. The default value is <code>false</code> for private devices.</p>
            exclude_app_packages_from_cleanup (list[str], optional): <p>An array of strings that specifies the list of app packages that should not be cleaned up from the device after a test run.</p> <p>The list of packages is considered only if you set <code>packageCleanup</code> to <code>true</code>.</p>
            reboot_after_use (bool, optional): <p>When set to <code>true</code>, Device Farm reboots the instance after a test run. The default value is <code>true</code>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_instance_profile_request.CreateInstanceProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_instance_profile_result.CreateInstanceProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_instance_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_instance_profile.async_create_instance_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateInstanceProfile")
        )
        input_: capo_device_farm.types.create_instance_profile_request.CreateInstanceProfileRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if package_cleanup is not None:
            input_["package_cleanup"] = package_cleanup
        if exclude_app_packages_from_cleanup is not None:
            input_["exclude_app_packages_from_cleanup"] = (
                exclude_app_packages_from_cleanup
            )
        if reboot_after_use is not None:
            input_["reboot_after_use"] = reboot_after_use

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_network_profile(
        self,
        *,
        project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        name: "capo_device_farm.types.name.Name",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        type: Optional[
            "capo_device_farm.types.network_profile_type.NetworkProfileType"
        ] = None,
        uplink_bandwidth_bits: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_bandwidth_bits: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_delay_ms: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_delay_ms: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_jitter_ms: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_jitter_ms: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_loss_percent: Optional[
            "capo_device_farm.types.percent_integer.PercentInteger"
        ] = None,
        downlink_loss_percent: Optional[
            "capo_device_farm.types.percent_integer.PercentInteger"
        ] = None,
    ) -> "capo_device_farm.types.create_network_profile_result.CreateNetworkProfileResult":
        """<p>Creates a network profile.</p>

        Args:
            project_arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to create a network profile.</p>
            name (str): <p>The name for the new network profile.</p>
            description (str, optional): <p>The description of the network profile.</p>
            type (capo_device_farm.types.network_profile_type.NetworkProfileType, optional): <p>The type of network profile to create. Valid values are listed here.</p>
            uplink_bandwidth_bits (int, optional): <p>The data throughput rate in bits per second, as an integer from 0 to 104857600.</p>
            downlink_bandwidth_bits (int, optional): <p>The data throughput rate in bits per second, as an integer from 0 to 104857600.</p>
            uplink_delay_ms (int, optional): <p>Delay time for all packets to destination in milliseconds as an integer from 0 to 2000.</p>
            downlink_delay_ms (int, optional): <p>Delay time for all packets to destination in milliseconds as an integer from 0 to 2000.</p>
            uplink_jitter_ms (int, optional): <p>Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000.</p>
            downlink_jitter_ms (int, optional): <p>Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000.</p>
            uplink_loss_percent (int, optional): <p>Proportion of transmitted packets that fail to arrive from 0 to 100 percent.</p>
            downlink_loss_percent (int, optional): <p>Proportion of received packets that fail to arrive from 0 to 100 percent.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_network_profile_request.CreateNetworkProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_network_profile_result.CreateNetworkProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_network_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_network_profile.async_create_network_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateNetworkProfile")
        )
        input_: capo_device_farm.types.create_network_profile_request.CreateNetworkProfileRequest = {
            "project_arn": project_arn,
            "name": name,
        }
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if uplink_bandwidth_bits is not None:
            input_["uplink_bandwidth_bits"] = uplink_bandwidth_bits
        if downlink_bandwidth_bits is not None:
            input_["downlink_bandwidth_bits"] = downlink_bandwidth_bits
        if uplink_delay_ms is not None:
            input_["uplink_delay_ms"] = uplink_delay_ms
        if downlink_delay_ms is not None:
            input_["downlink_delay_ms"] = downlink_delay_ms
        if uplink_jitter_ms is not None:
            input_["uplink_jitter_ms"] = uplink_jitter_ms
        if downlink_jitter_ms is not None:
            input_["downlink_jitter_ms"] = downlink_jitter_ms
        if uplink_loss_percent is not None:
            input_["uplink_loss_percent"] = uplink_loss_percent
        if downlink_loss_percent is not None:
            input_["downlink_loss_percent"] = downlink_loss_percent

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_project(
        self,
        *,
        name: "capo_device_farm.types.name.Name",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        default_job_timeout_minutes: Optional[
            "capo_device_farm.types.job_timeout_minutes.JobTimeoutMinutes"
        ] = None,
        vpc_config: Optional["capo_device_farm.types.vpc_config.VpcConfig"] = None,
        environment_variables: Optional[
            "capo_device_farm.types.environment_variables.EnvironmentVariables"
        ] = None,
        execution_role_arn: Optional[
            "capo_device_farm.types.amazon_role_resource_name.AmazonRoleResourceName"
        ] = None,
    ) -> "capo_device_farm.types.create_project_result.CreateProjectResult":
        """<p>Creates a project.</p>

        Args:
            name (str): <p>The project's name.</p>
            default_job_timeout_minutes (int, optional): <p>Sets the execution timeout value (in minutes) for a project. All test runs in this project use the specified execution timeout value unless overridden when scheduling a run.</p>
            vpc_config (capo_device_farm.types.vpc_config.VpcConfig, optional): <p>The VPC security groups and subnets that are attached to a project.</p>
            environment_variables (list[capo_device_farm.types.environment_variable.EnvironmentVariable], optional): <p> A set of environment variables which are used by default for all runs in the project. These environment variables are applied to the test run during the execution of a test spec file. </p> <p> For more information about using test spec files, please see <a href="https://docs.aws.amazon.com/devicefarm/latest/developerguide/custom-test-environments.html">Custom test environments </a> in <i>AWS Device Farm.</i> </p>
            execution_role_arn (str, optional): <p>An IAM role to be assumed by the test host for all runs in the project.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.tag_operation_exception.TagOperationException: <p>The operation was not successful. Try again.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_project_request.CreateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_project_result.CreateProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_project.async_create_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProject")
        )
        input_: capo_device_farm.types.create_project_request.CreateProjectRequest = {
            "name": name
        }
        if default_job_timeout_minutes is not None:
            input_["default_job_timeout_minutes"] = default_job_timeout_minutes
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables
        if execution_role_arn is not None:
            input_["execution_role_arn"] = execution_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_remote_access_session(
        self,
        *,
        project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        device_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        app_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        instance_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        configuration: Optional[
            "capo_device_farm.types.create_remote_access_session_configuration.CreateRemoteAccessSessionConfiguration"
        ] = None,
        interaction_mode: Optional[
            "capo_device_farm.types.interaction_mode.InteractionMode"
        ] = None,
        skip_app_resign: Optional["capo_device_farm.types.boolean.Boolean"] = None,
    ) -> "capo_device_farm.types.create_remote_access_session_result.CreateRemoteAccessSessionResult":
        """<p>Specifies and starts a remote access session.</p>

        Args:
            project_arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to create a remote access session.</p>
            device_arn (str): <p>The ARN of the device for which you want to create a remote access session.</p>
            app_arn (str, optional): <p>The Amazon Resource Name (ARN) of the app to create the remote access session.</p>
            instance_arn (str, optional): <p>The Amazon Resource Name (ARN) of the device instance for which you want to create a remote access session.</p>
            name (str, optional): <p>The name of the remote access session to create.</p>
            configuration (capo_device_farm.types.create_remote_access_session_configuration.CreateRemoteAccessSessionConfiguration, optional): <p>The configuration information for the remote access session request.</p>
            interaction_mode (capo_device_farm.types.interaction_mode.InteractionMode, optional): <p>The interaction mode of the remote access session. Changing the interactive mode of remote access sessions is no longer available.</p>
            skip_app_resign (bool, optional): <p>When set to <code>true</code>, for private devices, Device Farm does not sign your app again. For public devices, Device Farm always signs your apps again.</p> <p>For more information on how Device Farm modifies your uploads during tests, see <a href="http://aws.amazon.com/device-farm/faqs/">Do you modify my app?</a> </p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a remote access session
            The following example creates a remote access session named MySession.

            >>> await client.create_remote_access_session(project_arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', device_arn='arn:aws:devicefarm:us-west-2::device:123EXAMPLE', name='MySession', configuration={'billingMethod': 'METERED'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_remote_access_session_request.CreateRemoteAccessSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_remote_access_session_result.CreateRemoteAccessSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_remote_access_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_remote_access_session.async_create_remote_access_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.create_remote_access_session_result.CreateRemoteAccessSessionResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.create_remote_access_session_result

            return capo_device_farm.types.create_remote_access_session_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateRemoteAccessSession", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.create_remote_access_session_request.CreateRemoteAccessSessionRequest = {
            "project_arn": project_arn,
            "device_arn": device_arn,
        }
        if app_arn is not None:
            input_["app_arn"] = app_arn
        if instance_arn is not None:
            input_["instance_arn"] = instance_arn
        if name is not None:
            input_["name"] = name
        if configuration is not None:
            input_["configuration"] = configuration
        if interaction_mode is not None:
            input_["interaction_mode"] = interaction_mode
        if skip_app_resign is not None:
            input_["skip_app_resign"] = skip_app_resign

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_test_grid_project(
        self,
        *,
        name: "capo_device_farm.types.resource_name.ResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        description: Optional[
            "capo_device_farm.types.resource_description.ResourceDescription"
        ] = None,
        vpc_config: Optional[
            "capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig"
        ] = None,
    ) -> "capo_device_farm.types.create_test_grid_project_result.CreateTestGridProjectResult":
        """<p>Creates a Selenium testing project. Projects are used to track <a>TestGridSession</a> instances.</p>

        Args:
            name (str): <p>Human-readable name of the Selenium testing project.</p>
            description (str, optional): <p>Human-readable description of the project.</p>
            vpc_config (capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig, optional): <p>The VPC security groups and subnets that are attached to a project.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_test_grid_project_request.CreateTestGridProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_test_grid_project_result.CreateTestGridProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_test_grid_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_test_grid_project.async_create_test_grid_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTestGridProject")
        )
        input_: capo_device_farm.types.create_test_grid_project_request.CreateTestGridProjectRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_test_grid_url(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        expires_in_seconds: "capo_device_farm.types.test_grid_url_expires_in_seconds_input.TestGridUrlExpiresInSecondsInput",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.create_test_grid_url_result.CreateTestGridUrlResult":
        """<p>Creates a signed, short-term URL that can be passed to a Selenium <code>RemoteWebDriver</code> constructor.</p>

        Args:
            project_arn (str): <p>ARN (from <a>CreateTestGridProject</a> or <a>ListTestGridProjects</a>) to associate with the short-term URL. </p>
            expires_in_seconds (int): <p>Lifetime, in seconds, of the URL.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_test_grid_url_request.CreateTestGridUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_test_grid_url_result.CreateTestGridUrlResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_test_grid_url

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_test_grid_url.async_create_test_grid_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.create_test_grid_url_result.CreateTestGridUrlResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.create_test_grid_url_result

            return capo_device_farm.types.create_test_grid_url_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateTestGridUrl", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.create_test_grid_url_request.CreateTestGridUrlRequest = {
            "project_arn": project_arn,
            "expires_in_seconds": expires_in_seconds,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_upload(
        self,
        *,
        project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        name: "capo_device_farm.types.name.Name",
        type: "capo_device_farm.types.upload_type.UploadType",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        content_type: Optional[
            "capo_device_farm.types.content_type.ContentType"
        ] = None,
    ) -> "capo_device_farm.types.create_upload_result.CreateUploadResult":
        """<p>Uploads an app or test scripts.</p>

        Args:
            project_arn (str): <p>The ARN of the project for the upload.</p>
            name (str): <p>The upload's file name. The name should not contain any forward slashes (<code>/</code>). If you are uploading an iOS app, the file name must end with the <code>.ipa</code> extension. If you are uploading an Android app, the file name must end with the <code>.apk</code> extension. For all others, the file name must end with the <code>.zip</code> file extension.</p>
            type (capo_device_farm.types.upload_type.UploadType): <p>The upload's upload type.</p> <p>Must be one of the following values:</p> <ul> <li> <p>ANDROID_APP</p> </li> <li> <p>IOS_APP</p> </li> <li> <p>WEB_APP</p> </li> <li> <p>EXTERNAL_DATA</p> </li> <li> <p>APPIUM_JAVA_JUNIT_TEST_PACKAGE</p> </li> <li> <p>APPIUM_JAVA_TESTNG_TEST_PACKAGE</p> </li> <li> <p>APPIUM_PYTHON_TEST_PACKAGE</p> </li> <li> <p>APPIUM_NODE_TEST_PACKAGE</p> </li> <li> <p>APPIUM_RUBY_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_PYTHON_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_NODE_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_RUBY_TEST_PACKAGE</p> </li> <li> <p>INSTRUMENTATION_TEST_PACKAGE</p> </li> <li> <p>XCTEST_TEST_PACKAGE</p> </li> <li> <p>XCTEST_UI_TEST_PACKAGE</p> </li> <li> <p>APPIUM_JAVA_JUNIT_TEST_SPEC</p> </li> <li> <p>APPIUM_JAVA_TESTNG_TEST_SPEC</p> </li> <li> <p>APPIUM_PYTHON_TEST_SPEC</p> </li> <li> <p>APPIUM_NODE_TEST_SPEC</p> </li> <li> <p>APPIUM_RUBY_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_JAVA_JUNIT_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_JAVA_TESTNG_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_PYTHON_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_NODE_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_RUBY_TEST_SPEC</p> </li> <li> <p>INSTRUMENTATION_TEST_SPEC</p> </li> <li> <p>XCTEST_UI_TEST_SPEC</p> </li> </ul> <p> If you call <code>CreateUpload</code> with <code>WEB_APP</code> specified, AWS Device Farm throws an <code>ArgumentException</code> error.</p>
            content_type (str, optional): <p>The upload's content type (for example, <code>application/octet-stream</code>).</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_upload_request.CreateUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_upload_result.CreateUploadResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_upload

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_upload.async_create_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.create_upload_result.CreateUploadResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.create_upload_result

            return capo_device_farm.types.create_upload_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateUpload", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.create_upload_request.CreateUploadRequest = {
            "project_arn": project_arn,
            "name": name,
            "type": type,
        }
        if content_type is not None:
            input_["content_type"] = content_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_vpce_configuration(
        self,
        *,
        vpce_configuration_name: "capo_device_farm.types.vpce_configuration_name.VPCEConfigurationName",
        vpce_service_name: "capo_device_farm.types.vpce_service_name.VPCEServiceName",
        service_dns_name: "capo_device_farm.types.service_dns_name.ServiceDnsName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        vpce_configuration_description: Optional[
            "capo_device_farm.types.vpce_configuration_description.VPCEConfigurationDescription"
        ] = None,
    ) -> "capo_device_farm.types.create_vpce_configuration_result.CreateVPCEConfigurationResult":
        """<p>Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint.</p>

        Args:
            vpce_configuration_name (str): <p>The friendly name you give to your VPC endpoint configuration, to manage your configurations more easily.</p>
            vpce_service_name (str): <p>The name of the VPC endpoint service running in your AWS account that you want Device Farm to test.</p>
            service_dns_name (str): <p>The DNS name of the service running in your VPC that you want Device Farm to test.</p>
            vpce_configuration_description (str, optional): <p>An optional description that provides details about your VPC endpoint configuration.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.create_vpce_configuration_request.CreateVPCEConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.create_vpce_configuration_result.CreateVPCEConfigurationResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.create_vpce_configuration

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.create_vpce_configuration.async_create_vpce_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVPCEConfiguration")
        )
        input_: capo_device_farm.types.create_vpce_configuration_request.CreateVPCEConfigurationRequest = {
            "vpce_configuration_name": vpce_configuration_name,
            "vpce_service_name": vpce_service_name,
            "service_dns_name": service_dns_name,
        }
        if vpce_configuration_description is not None:
            input_["vpce_configuration_description"] = vpce_configuration_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_device_pool(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_device_pool_result.DeleteDevicePoolResult":
        """<p>Deletes a device pool given the pool ARN. Does not allow deletion of curated pools owned by the system.</p>

        Args:
            arn (str): <p>Represents the Amazon Resource Name (ARN) of the Device Farm device pool to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a device pool
            The following example deletes a specific device pool.

            >>> await client.delete_device_pool(arn='arn:aws:devicefarm:us-west-2::devicepool:123-456-EXAMPLE-GUID')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_device_pool_request.DeleteDevicePoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_device_pool_result.DeleteDevicePoolResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_device_pool

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_device_pool.async_delete_device_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDevicePool")
        )
        input_: capo_device_farm.types.delete_device_pool_request.DeleteDevicePoolRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_instance_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_instance_profile_result.DeleteInstanceProfileResult":
        """<p>Deletes a profile that can be applied to one or more private device instances.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the instance profile you are requesting to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_instance_profile_request.DeleteInstanceProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_instance_profile_result.DeleteInstanceProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_instance_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_instance_profile.async_delete_instance_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInstanceProfile")
        )
        input_: capo_device_farm.types.delete_instance_profile_request.DeleteInstanceProfileRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_network_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_network_profile_result.DeleteNetworkProfileResult":
        """<p>Deletes a network profile.</p>

        Args:
            arn (str): <p>The ARN of the network profile to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_network_profile_request.DeleteNetworkProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_network_profile_result.DeleteNetworkProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_network_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_network_profile.async_delete_network_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNetworkProfile")
        )
        input_: capo_device_farm.types.delete_network_profile_request.DeleteNetworkProfileRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_project(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_project_result.DeleteProjectResult":
        """<p>Deletes an AWS Device Farm project, given the project ARN. You cannot delete a project if it has an active run or session.</p> <important> <p>You cannot undo this operation.</p> </important>

        Args:
            arn (str): <p>Represents the Amazon Resource Name (ARN) of the Device Farm project to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a project
            The following example deletes a specific project.

            >>> await client.delete_project(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_project_request.DeleteProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_project_result.DeleteProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_project.async_delete_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProject")
        )
        input_: capo_device_farm.types.delete_project_request.DeleteProjectRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_remote_access_session(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_remote_access_session_result.DeleteRemoteAccessSessionResult":
        """<p>Deletes a completed remote access session and its results. You cannot delete a remote access session if it is still active.</p> <important> <p>You cannot undo this operation.</p> </important>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the session for which you want to delete remote access.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a specific remote access session
            The following example deletes a specific remote access session.

            >>> await client.delete_remote_access_session(arn='arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_remote_access_session_request.DeleteRemoteAccessSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_remote_access_session_result.DeleteRemoteAccessSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_remote_access_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_remote_access_session.async_delete_remote_access_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRemoteAccessSession")
        )
        input_: capo_device_farm.types.delete_remote_access_session_request.DeleteRemoteAccessSessionRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_run(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_run_result.DeleteRunResult":
        """<p>Deletes the run, given the run ARN. You cannot delete a run if it is still active.</p> <important> <p>You cannot undo this operation.</p> </important>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) for the run to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a run
            The following example deletes a specific test run.

            >>> await client.delete_run(arn='arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_run_request.DeleteRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_run_result.DeleteRunResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_run

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_run.async_delete_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRun")
        )
        input_: capo_device_farm.types.delete_run_request.DeleteRunRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_test_grid_project(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_test_grid_project_result.DeleteTestGridProjectResult":
        """<p> Deletes a Selenium testing project and all content generated under it. You cannot delete a project if it has active sessions.</p> <important> <p>You cannot undo this operation.</p> </important>

        Args:
            project_arn (str): <p>The ARN of the project to delete, from <a>CreateTestGridProject</a> or <a>ListTestGridProjects</a>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.cannot_delete_exception.CannotDeleteException: <p>The requested object could not be deleted.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_test_grid_project_request.DeleteTestGridProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_test_grid_project_result.DeleteTestGridProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_test_grid_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_test_grid_project.async_delete_test_grid_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTestGridProject")
        )
        input_: capo_device_farm.types.delete_test_grid_project_request.DeleteTestGridProjectRequest = {
            "project_arn": project_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_upload(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_upload_result.DeleteUploadResult":
        """<p>Deletes an upload given the upload ARN.</p>

        Args:
            arn (str): <p>Represents the Amazon Resource Name (ARN) of the Device Farm upload to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a specific upload
            The following example deletes a specific upload.

            >>> await client.delete_upload(arn='arn:aws:devicefarm:us-west-2:123456789101:upload:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_upload_request.DeleteUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_upload_result.DeleteUploadResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_upload

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_upload.async_delete_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteUpload")
        )
        input_: capo_device_farm.types.delete_upload_request.DeleteUploadRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vpce_configuration(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.delete_vpce_configuration_result.DeleteVPCEConfigurationResult":
        """<p>Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to delete.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.invalid_operation_exception.InvalidOperationException: <p>There was an error with the update request, or you do not have sufficient permissions to update this VPC endpoint configuration.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.delete_vpce_configuration_request.DeleteVPCEConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.delete_vpce_configuration_result.DeleteVPCEConfigurationResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.delete_vpce_configuration

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.delete_vpce_configuration.async_delete_vpce_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVPCEConfiguration")
        )
        input_: capo_device_farm.types.delete_vpce_configuration_request.DeleteVPCEConfigurationRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_settings(
        self, *, config_overrides: Optional[AsyncDeviceFarmClientConfig] = None
    ) -> "capo_device_farm.types.get_account_settings_result.GetAccountSettingsResult":
        """<p>Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about account settings
            The following example returns information about your Device Farm account settings.

            >>> await client.get_account_settings()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_account_settings_request.GetAccountSettingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_account_settings_result.GetAccountSettingsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_account_settings

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_account_settings.async_get_account_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountSettings")
        )
        input_: capo_device_farm.types.get_account_settings_request.GetAccountSettingsRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_device(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_device_result.GetDeviceResult":
        """<p>Gets information about a unique device type.</p>

        Args:
            arn (str): <p>The device type's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a device
            The following example returns information about a specific device.

            >>> await client.get_device(arn='arn:aws:devicefarm:us-west-2::device:123EXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_device_request.GetDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_device_result.GetDeviceResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_device

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_device.async_get_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDevice")
        )
        input_: capo_device_farm.types.get_device_request.GetDeviceRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_device_instance(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_device_instance_result.GetDeviceInstanceResult":
        """<p>Returns information about a device instance that belongs to a private device fleet.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the instance you're requesting information about.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_device_instance_request.GetDeviceInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_device_instance_result.GetDeviceInstanceResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_device_instance

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_device_instance.async_get_device_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDeviceInstance")
        )
        input_: capo_device_farm.types.get_device_instance_request.GetDeviceInstanceRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_device_pool(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_device_pool_result.GetDevicePoolResult":
        """<p>Gets information about a device pool.</p>

        Args:
            arn (str): <p>The device pool's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a device pool
            The following example returns information about a specific device pool, given a project ARN.

            >>> await client.get_device_pool(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_device_pool_request.GetDevicePoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_device_pool_result.GetDevicePoolResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_device_pool

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_device_pool.async_get_device_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDevicePool")
        )
        input_: capo_device_farm.types.get_device_pool_request.GetDevicePoolRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_device_pool_compatibility(
        self,
        *,
        device_pool_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        app_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        test_type: Optional["capo_device_farm.types.test_type.TestType"] = None,
        test: Optional[
            "capo_device_farm.types.schedule_run_test.ScheduleRunTest"
        ] = None,
        configuration: Optional[
            "capo_device_farm.types.schedule_run_configuration.ScheduleRunConfiguration"
        ] = None,
        project_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
    ) -> "capo_device_farm.types.get_device_pool_compatibility_result.GetDevicePoolCompatibilityResult":
        """<p>Gets information about compatibility with a device pool.</p>

        Args:
            device_pool_arn (str): <p>The device pool's ARN.</p>
            app_arn (str, optional): <p>The ARN of the app that is associated with the specified device pool.</p>
            test_type (capo_device_farm.types.test_type.TestType, optional): <p>The test type for the specified device pool.</p> <p>Allowed values include the following:</p> <ul> <li> <p>BUILTIN_FUZZ.</p> </li> <li> <p>APPIUM_JAVA_JUNIT.</p> </li> <li> <p>APPIUM_JAVA_TESTNG.</p> </li> <li> <p>APPIUM_PYTHON.</p> </li> <li> <p>APPIUM_NODE.</p> </li> <li> <p>APPIUM_RUBY.</p> </li> <li> <p>APPIUM_WEB_JAVA_JUNIT.</p> </li> <li> <p>APPIUM_WEB_JAVA_TESTNG.</p> </li> <li> <p>APPIUM_WEB_PYTHON.</p> </li> <li> <p>APPIUM_WEB_NODE.</p> </li> <li> <p>APPIUM_WEB_RUBY.</p> </li> <li> <p>INSTRUMENTATION.</p> </li> <li> <p>XCTEST.</p> </li> <li> <p>XCTEST_UI.</p> </li> </ul>
            test (capo_device_farm.types.schedule_run_test.ScheduleRunTest, optional): <p>Information about the uploaded test to be run against the device pool.</p>
            configuration (capo_device_farm.types.schedule_run_configuration.ScheduleRunConfiguration, optional): <p>An object that contains information about the settings for a run.</p>
            project_arn (str, optional): <p>The ARN of the project for which you want to check device pool compatibility.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about the compatibility of a device pool
            The following example returns information about the compatibility of a specific device pool, given its ARN.

            >>> await client.get_device_pool_compatibility(device_pool_arn='arn:aws:devicefarm:us-west-2::devicepool:123-456-EXAMPLE-GUID', app_arn='arn:aws:devicefarm:us-west-2::app:123-456-EXAMPLE-GUID', test_type='APPIUM_PYTHON')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_device_pool_compatibility_request.GetDevicePoolCompatibilityRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_device_pool_compatibility_result.GetDevicePoolCompatibilityResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_device_pool_compatibility

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_device_pool_compatibility.async_get_device_pool_compatibility(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDevicePoolCompatibility")
        )
        input_: capo_device_farm.types.get_device_pool_compatibility_request.GetDevicePoolCompatibilityRequest = {
            "device_pool_arn": device_pool_arn
        }
        if app_arn is not None:
            input_["app_arn"] = app_arn
        if test_type is not None:
            input_["test_type"] = test_type
        if test is not None:
            input_["test"] = test
        if configuration is not None:
            input_["configuration"] = configuration
        if project_arn is not None:
            input_["project_arn"] = project_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_instance_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_instance_profile_result.GetInstanceProfileResult":
        """<p>Returns information about the specified instance profile.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of an instance profile.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_instance_profile_request.GetInstanceProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_instance_profile_result.GetInstanceProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_instance_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_instance_profile.async_get_instance_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInstanceProfile")
        )
        input_: capo_device_farm.types.get_instance_profile_request.GetInstanceProfileRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_job(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_job_result.GetJobResult":
        """<p>Gets information about a job.</p>

        Args:
            arn (str): <p>The job's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a job
            The following example returns information about a specific job.

            >>> await client.get_job(arn='arn:aws:devicefarm:us-west-2::job:123-456-EXAMPLE-GUID')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_job_request.GetJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_job_result.GetJobResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_job

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_job.async_get_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.get_job_result.GetJobResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.get_job_result

            return capo_device_farm.types.get_job_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetJob", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.get_job_request.GetJobRequest = {"arn": arn}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_network_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_network_profile_result.GetNetworkProfileResult":
        """<p>Returns information about a network profile.</p>

        Args:
            arn (str): <p>The ARN of the network profile to return information about.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_network_profile_request.GetNetworkProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_network_profile_result.GetNetworkProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_network_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_network_profile.async_get_network_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkProfile")
        )
        input_: capo_device_farm.types.get_network_profile_request.GetNetworkProfileRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_offering_status(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.get_offering_status_result.GetOfferingStatusResult":
        """<p>Gets the current status and future status of all offerings purchased by an AWS account. The response indicates how many offerings are currently available and the offerings that will be available in the next period. The API returns a <code>NotEligible</code> error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a>.</p>

        Args:
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_offering_status_request.GetOfferingStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_offering_status_result.GetOfferingStatusResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_offering_status

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_offering_status.async_get_offering_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOfferingStatus")
        )
        input_: capo_device_farm.types.get_offering_status_request.GetOfferingStatusRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_offering_status(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.get_offering_status_result.GetOfferingStatusResult]":
        _token = next_token
        while True:
            _response = await self.get_offering_status(
                config_overrides=config_overrides,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_project(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_project_result.GetProjectResult":
        """<p>Gets information about a project.</p>

        Args:
            arn (str): <p>The project's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_project_request.GetProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_project_result.GetProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_project.async_get_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProject")
        )
        input_: capo_device_farm.types.get_project_request.GetProjectRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_remote_access_session(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_remote_access_session_result.GetRemoteAccessSessionResult":
        """<p>Returns a link to a currently running remote access session.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the remote access session about which you want to get session information.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get a remote access session
            The following example gets a specific remote access session.

            >>> await client.get_remote_access_session(arn='arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_remote_access_session_request.GetRemoteAccessSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_remote_access_session_result.GetRemoteAccessSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_remote_access_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_remote_access_session.async_get_remote_access_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.get_remote_access_session_result.GetRemoteAccessSessionResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.get_remote_access_session_result

            return capo_device_farm.types.get_remote_access_session_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetRemoteAccessSession", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.get_remote_access_session_request.GetRemoteAccessSessionRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_run(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_run_result.GetRunResult":
        """<p>Gets information about a run.</p>

        Args:
            arn (str): <p>The run's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_run_request.GetRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_run_result.GetRunResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_run

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_run.async_get_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.get_run_result.GetRunResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.get_run_result

            return capo_device_farm.types.get_run_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRun", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.get_run_request.GetRunRequest = {"arn": arn}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_suite(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_suite_result.GetSuiteResult":
        """<p>Gets information about a suite.</p>

        Args:
            arn (str): <p>The suite's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a test suite
            The following example gets information about a specific test suite.

            >>> await client.get_suite(arn='arn:aws:devicefarm:us-west-2:123456789101:suite:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_suite_request.GetSuiteRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_suite_result.GetSuiteResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_suite

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_suite.async_get_suite(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetSuite")
        )
        input_: capo_device_farm.types.get_suite_request.GetSuiteRequest = {"arn": arn}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_test_result.GetTestResult":
        """<p>Gets information about a test.</p>

        Args:
            arn (str): <p>The test's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a specific test
            The following example gets information about a specific test.

            >>> await client.get_test(arn='arn:aws:devicefarm:us-west-2:123456789101:test:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_test_request.GetTestRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_test_result.GetTestResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_test

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_test.async_get_test(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTest")
        )
        input_: capo_device_farm.types.get_test_request.GetTestRequest = {"arn": arn}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test_grid_project(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_test_grid_project_result.GetTestGridProjectResult":
        """<p>Retrieves information about a Selenium testing project.</p>

        Args:
            project_arn (str): <p>The ARN of the Selenium testing project, from either <a>CreateTestGridProject</a> or <a>ListTestGridProjects</a>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_test_grid_project_request.GetTestGridProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_test_grid_project_result.GetTestGridProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_test_grid_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_test_grid_project.async_get_test_grid_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTestGridProject")
        )
        input_: capo_device_farm.types.get_test_grid_project_request.GetTestGridProjectRequest = {
            "project_arn": project_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_test_grid_session(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        project_arn: Optional[
            "capo_device_farm.types.device_farm_arn.DeviceFarmArn"
        ] = None,
        session_id: Optional["capo_device_farm.types.resource_id.ResourceId"] = None,
        session_arn: Optional[
            "capo_device_farm.types.device_farm_arn.DeviceFarmArn"
        ] = None,
    ) -> "capo_device_farm.types.get_test_grid_session_result.GetTestGridSessionResult":
        """<p>A session is an instance of a browser created through a <code>RemoteWebDriver</code> with the URL from <code> CreateTestGridUrlResult</code>. You can use the following to look up sessions:</p> <ul> <li> <p>The session ARN.</p> </li> <li> <p>The project ARN and a session ID.</p> </li> </ul> <p></p>

        Args:
            project_arn (str, optional): <p>The ARN for the project that this session belongs to. See <a>CreateTestGridProject</a> and <a>ListTestGridProjects</a>.</p>
            session_id (str, optional): <p>An ID associated with this session.</p>
            session_arn (str, optional): <p>An ARN that uniquely identifies a <a>TestGridSession</a>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_test_grid_session_request.GetTestGridSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_test_grid_session_result.GetTestGridSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_test_grid_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_test_grid_session.async_get_test_grid_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTestGridSession")
        )
        input_: capo_device_farm.types.get_test_grid_session_request.GetTestGridSessionRequest = {}
        if project_arn is not None:
            input_["project_arn"] = project_arn
        if session_id is not None:
            input_["session_id"] = session_id
        if session_arn is not None:
            input_["session_arn"] = session_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_upload(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_upload_result.GetUploadResult":
        """<p>Gets information about an upload.</p>

        Args:
            arn (str): <p>The upload's ARN.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a specific upload
            The following example gets information about a specific upload.

            >>> await client.get_upload(arn='arn:aws:devicefarm:us-west-2:123456789101:upload:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_upload_request.GetUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_upload_result.GetUploadResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_upload

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_upload.async_get_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.get_upload_result.GetUploadResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.get_upload_result

            return capo_device_farm.types.get_upload_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetUpload", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.get_upload_request.GetUploadRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vpce_configuration(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.get_vpce_configuration_result.GetVPCEConfigurationResult":
        """<p>Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to describe.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.get_vpce_configuration_request.GetVPCEConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.get_vpce_configuration_result.GetVPCEConfigurationResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.get_vpce_configuration

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.get_vpce_configuration.async_get_vpce_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVPCEConfiguration")
        )
        input_: capo_device_farm.types.get_vpce_configuration_request.GetVPCEConfigurationRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def install_to_remote_access_session(
        self,
        *,
        remote_access_session_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        app_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.install_to_remote_access_session_result.InstallToRemoteAccessSessionResult":
        """<p>Installs an application to the device in a remote access session. For Android applications, the file must be in .apk format. For iOS applications, the file must be in .ipa format.</p>

        Args:
            remote_access_session_arn (str): <p>The Amazon Resource Name (ARN) of the remote access session about which you are requesting information.</p>
            app_arn (str): <p>The ARN of the app about which you are requesting information.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To install to a remote access session
            The following example installs a specific app to a device in a specific remote access session.

            >>> await client.install_to_remote_access_session(remote_access_session_arn='arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456', app_arn='arn:aws:devicefarm:us-west-2:123456789101:app:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.install_to_remote_access_session_request.InstallToRemoteAccessSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.install_to_remote_access_session_result.InstallToRemoteAccessSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.install_to_remote_access_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.install_to_remote_access_session.async_install_to_remote_access_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.install_to_remote_access_session_result.InstallToRemoteAccessSessionResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.install_to_remote_access_session_result

            return capo_device_farm.types.install_to_remote_access_session_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "InstallToRemoteAccessSession", redact_output=_redact_output
            ),
        )
        input_: capo_device_farm.types.install_to_remote_access_session_request.InstallToRemoteAccessSessionRequest = {
            "remote_access_session_arn": remote_access_session_arn,
            "app_arn": app_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_artifacts(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        type: "capo_device_farm.types.artifact_category.ArtifactCategory",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_artifacts_result.ListArtifactsResult":
        """<p>Gets information about artifacts.</p>

        Args:
            arn (str): <p>The run, job, suite, or test ARN.</p>
            type (capo_device_farm.types.artifact_category.ArtifactCategory): <p>The artifacts' type.</p> <p>Allowed values include:</p> <ul> <li> <p>FILE</p> </li> <li> <p>LOG</p> </li> <li> <p>SCREENSHOT</p> </li> </ul>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list artifacts for a resource
            The following example lists screenshot artifacts for a specific run.

            >>> await client.list_artifacts(arn='arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456', type='SCREENSHOT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_artifacts_request.ListArtifactsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_artifacts_result.ListArtifactsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_artifacts

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_artifacts.async_list_artifacts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListArtifacts")
        )
        input_: capo_device_farm.types.list_artifacts_request.ListArtifactsRequest = {
            "arn": arn,
            "type": type,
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

    async def iter_list_artifacts(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        type: "capo_device_farm.types.artifact_category.ArtifactCategory",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.artifact.Artifact]":
        _token = next_token
        while True:
            _response = await self.list_artifacts(
                config_overrides=config_overrides,
                arn=arn,
                type=type,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("artifacts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_device_instances(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_results: Optional["capo_device_farm.types.integer.Integer"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_device_farm.types.list_device_instances_result.ListDeviceInstancesResult"
    ):
        """<p>Returns information about the private device instances associated with one or more AWS accounts.</p>

        Args:
            max_results (int, optional): <p>An integer that specifies the maximum number of items you want to return in the API response.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_device_instances_request.ListDeviceInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_device_instances_result.ListDeviceInstancesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_device_instances

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_device_instances.async_list_device_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDeviceInstances")
        )
        input_: capo_device_farm.types.list_device_instances_request.ListDeviceInstancesRequest = {}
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

    async def list_device_pools(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional["capo_device_farm.types.device_pool_type.DevicePoolType"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_device_pools_result.ListDevicePoolsResult":
        """<p>Gets information about device pools.</p>

        Args:
            arn (str): <p>The project ARN.</p>
            type (capo_device_farm.types.device_pool_type.DevicePoolType, optional): <p>The device pools' type.</p> <p>Allowed values include:</p> <ul> <li> <p>CURATED: A device pool that is created and managed by AWS Device Farm.</p> </li> <li> <p>PRIVATE: A device pool that is created and managed by the device pool developer.</p> </li> </ul>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about device pools
            The following example returns information about the private device pools in a specific project.

            >>> await client.list_device_pools(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', type='PRIVATE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_device_pools_request.ListDevicePoolsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_device_pools_result.ListDevicePoolsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_device_pools

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_device_pools.async_list_device_pools(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDevicePools")
        )
        input_: capo_device_farm.types.list_device_pools_request.ListDevicePoolsRequest = {
            "arn": arn
        }
        if type is not None:
            input_["type"] = type
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_device_pools(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional["capo_device_farm.types.device_pool_type.DevicePoolType"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.device_pool.DevicePool]":
        _token = next_token
        while True:
            _response = await self.list_device_pools(
                config_overrides=config_overrides,
                arn=arn,
                type=type,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("device_pools",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_devices(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional["capo_device_farm.types.device_filters.DeviceFilters"] = None,
    ) -> "capo_device_farm.types.list_devices_result.ListDevicesResult":
        """<p>Gets information about unique device types.</p>

        Args:
            arn (str, optional): <p>The Amazon Resource Name (ARN) of the project.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>
            filters (list[capo_device_farm.types.device_filter.DeviceFilter], optional): <p>Used to select a set of devices. A filter is made up of an attribute, an operator, and one or more values.</p> <ul> <li> <p>Attribute: The aspect of a device such as platform or model used as the selection criteria in a device filter.</p> <p>Allowed values include:</p> <ul> <li> <p>ARN: The Amazon Resource Name (ARN) of the device (for example, <code>arn:aws:devicefarm:us-west-2::device:12345Example</code>).</p> </li> <li> <p>PLATFORM: The device platform. Valid values are ANDROID or IOS.</p> </li> <li> <p>OS_VERSION: The operating system version (for example, 10.3.2).</p> </li> <li> <p>MODEL: The device model (for example, iPad 5th Gen).</p> </li> <li> <p>AVAILABILITY: The current availability of the device. Valid values are AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE.</p> </li> <li> <p>FORM_FACTOR: The device form factor. Valid values are PHONE or TABLET.</p> </li> <li> <p>DEVICE_TYPE: The device type. Valid values are PHYSICAL or VIRTUAL.</p> </li> <li> <p>MANUFACTURER: The device manufacturer (for example, Apple).</p> </li> <li> <p>REMOTE_ACCESS_ENABLED: Whether the device is enabled for remote access. Valid values are TRUE or FALSE.</p> </li> <li> <p>REMOTE_DEBUG_ENABLED: Whether the device is enabled for remote debugging. Valid values are TRUE or FALSE. Because remote debugging is <a href="https://docs.aws.amazon.com/devicefarm/latest/developerguide/history.html">no longer supported</a>, this attribute is ignored.</p> </li> <li> <p>INSTANCE_ARN: The Amazon Resource Name (ARN) of the device instance.</p> </li> <li> <p>INSTANCE_LABELS: The label of the device instance.</p> </li> <li> <p>FLEET_TYPE: The fleet type. Valid values are PUBLIC or PRIVATE.</p> </li> </ul> </li> <li> <p>Operator: The filter operator.</p> <ul> <li> <p>The EQUALS operator is available for every attribute except INSTANCE_LABELS.</p> </li> <li> <p>The CONTAINS operator is available for the INSTANCE_LABELS and MODEL attributes.</p> </li> <li> <p>The IN and NOT_IN operators are available for the ARN, OS_VERSION, MODEL, MANUFACTURER, and INSTANCE_ARN attributes.</p> </li> <li> <p>The LESS_THAN, GREATER_THAN, LESS_THAN_OR_EQUALS, and GREATER_THAN_OR_EQUALS operators are also available for the OS_VERSION attribute.</p> </li> </ul> </li> <li> <p>Values: An array of one or more filter values.</p> <ul> <li> <p>The IN and NOT_IN operators take a values array that has one or more elements.</p> </li> <li> <p>The other operators require an array with a single element.</p> </li> <li> <p>In a request, the AVAILABILITY attribute takes the following values: AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE.</p> </li> </ul> </li> </ul>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about devices
            The following example returns information about the available devices in a specific project.

            >>> await client.list_devices(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_devices_request.ListDevicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_devices_result.ListDevicesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_devices

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_devices.async_list_devices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDevices")
        )
        input_: capo_device_farm.types.list_devices_request.ListDevicesRequest = {}
        if arn is not None:
            input_["arn"] = arn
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

    async def iter_list_devices(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional["capo_device_farm.types.device_filters.DeviceFilters"] = None,
    ) -> "AsyncIterator[capo_device_farm.types.device.Device]":
        _token = next_token
        while True:
            _response = await self.list_devices(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
                filters=filters,
            )
            _page = _resolve_path(_response, ("devices",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_instance_profiles(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_results: Optional["capo_device_farm.types.integer.Integer"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_instance_profiles_result.ListInstanceProfilesResult":
        """<p>Returns information about all the instance profiles in an AWS account.</p>

        Args:
            max_results (int, optional): <p>An integer that specifies the maximum number of items you want to return in the API response.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_instance_profiles_request.ListInstanceProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_instance_profiles_result.ListInstanceProfilesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_instance_profiles

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_instance_profiles.async_list_instance_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInstanceProfiles")
        )
        input_: capo_device_farm.types.list_instance_profiles_request.ListInstanceProfilesRequest = {}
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

    async def list_jobs(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_jobs_result.ListJobsResult":
        """<p>Gets information about jobs for a given test run.</p>

        Args:
            arn (str): <p>The run's Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about jobs
            The following example returns information about jobs in a specific project.

            >>> await client.list_jobs(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_jobs_request.ListJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_jobs_result.ListJobsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_jobs

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_jobs.async_list_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.list_jobs_result.ListJobsResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.list_jobs_result

            return capo_device_farm.types.list_jobs_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJobs", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.list_jobs_request.ListJobsRequest = {"arn": arn}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_jobs(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.job.Job]":
        _token = next_token
        while True:
            _response = await self.list_jobs(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("jobs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_network_profiles(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional[
            "capo_device_farm.types.network_profile_type.NetworkProfileType"
        ] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_device_farm.types.list_network_profiles_result.ListNetworkProfilesResult"
    ):
        """<p>Returns the list of available network profiles.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to list network profiles.</p>
            type (capo_device_farm.types.network_profile_type.NetworkProfileType, optional): <p>The type of network profile to return information about. Valid values are listed here.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_network_profiles_request.ListNetworkProfilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_network_profiles_result.ListNetworkProfilesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_network_profiles

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_network_profiles.async_list_network_profiles(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNetworkProfiles")
        )
        input_: capo_device_farm.types.list_network_profiles_request.ListNetworkProfilesRequest = {
            "arn": arn
        }
        if type is not None:
            input_["type"] = type
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_offering_promotions(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_offering_promotions_result.ListOfferingPromotionsResult":
        """<p>Returns a list of offering promotions. Each offering promotion record contains the ID and description of the promotion. The API returns a <code>NotEligible</code> error if the caller is not permitted to invoke the operation. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you must be able to invoke this operation.</p>

        Args:
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_offering_promotions_request.ListOfferingPromotionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_offering_promotions_result.ListOfferingPromotionsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_offering_promotions

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_offering_promotions.async_list_offering_promotions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOfferingPromotions")
        )
        input_: capo_device_farm.types.list_offering_promotions_request.ListOfferingPromotionsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_offerings(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_offerings_result.ListOfferingsResult":
        """<p>Returns a list of products or offerings that the user can manage through the API. Each offering record indicates the recurring price per unit and the frequency for that offering. The API returns a <code>NotEligible</code> error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a>.</p>

        Args:
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about device offerings
            The following example returns information about available device offerings.

            >>> await client.list_offerings(next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE=')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_offerings_request.ListOfferingsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_offerings_result.ListOfferingsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_offerings

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_offerings.async_list_offerings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOfferings")
        )
        input_: capo_device_farm.types.list_offerings_request.ListOfferingsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_offerings(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.offering.Offering]":
        _token = next_token
        while True:
            _response = await self.list_offerings(
                config_overrides=config_overrides,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("offerings",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_offering_transactions(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_offering_transactions_result.ListOfferingTransactionsResult":
        """<p>Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. The list is paginated and ordered by a descending timestamp (most recent transactions are first). The API returns a <code>NotEligible</code> error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a>.</p>

        Args:
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_offering_transactions_request.ListOfferingTransactionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_offering_transactions_result.ListOfferingTransactionsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_offering_transactions

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_offering_transactions.async_list_offering_transactions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOfferingTransactions")
        )
        input_: capo_device_farm.types.list_offering_transactions_request.ListOfferingTransactionsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_offering_transactions(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "AsyncIterator[capo_device_farm.types.offering_transaction.OfferingTransaction]"
    ):
        _token = next_token
        while True:
            _response = await self.list_offering_transactions(
                config_overrides=config_overrides,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("offering_transactions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_projects(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_projects_result.ListProjectsResult":
        """<p>Gets information about projects.</p>

        Args:
            arn (str, optional): <p>Optional. If no Amazon Resource Name (ARN) is specified, then AWS Device Farm returns a list of all projects for the AWS account. You can also specify a project ARN.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_projects_request.ListProjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_projects_result.ListProjectsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_projects

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_projects.async_list_projects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProjects")
        )
        input_: capo_device_farm.types.list_projects_request.ListProjectsRequest = {}
        if arn is not None:
            input_["arn"] = arn
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_projects(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.project.Project]":
        _token = next_token
        while True:
            _response = await self.list_projects(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("projects",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_remote_access_sessions(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_remote_access_sessions_result.ListRemoteAccessSessionsResult":
        """<p>Returns a list of all currently running remote access sessions.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project about which you are requesting information.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a remote access session
            The following example returns information about a specific Device Farm remote access session.

            >>> await client.list_remote_access_sessions(arn='arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE=')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_remote_access_sessions_request.ListRemoteAccessSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_remote_access_sessions_result.ListRemoteAccessSessionsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_remote_access_sessions

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_remote_access_sessions.async_list_remote_access_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.list_remote_access_sessions_result.ListRemoteAccessSessionsResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.list_remote_access_sessions_result

            return capo_device_farm.types.list_remote_access_sessions_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListRemoteAccessSessions", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.list_remote_access_sessions_request.ListRemoteAccessSessionsRequest = {
            "arn": arn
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

    async def list_runs(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_runs_result.ListRunsResult":
        """<p>Gets information about runs, given an AWS Device Farm project ARN.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to list runs.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_runs_request.ListRunsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_runs_result.ListRunsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_runs

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_runs.async_list_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.list_runs_result.ListRunsResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.list_runs_result

            return capo_device_farm.types.list_runs_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRuns", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.list_runs_request.ListRunsRequest = {"arn": arn}
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_runs(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.run.Run]":
        _token = next_token
        while True:
            _response = await self.list_runs(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("runs",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_samples(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_samples_result.ListSamplesResult":
        """<p>Gets information about samples, given an AWS Device Farm job ARN.</p> <important> <p>Device Farm does not support performance data samples during test executions.</p> </important>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the job used to list samples.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about samples
            The following example returns information about samples, given a specific Device Farm project.

            >>> await client.list_samples(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_samples_request.ListSamplesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_samples_result.ListSamplesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_samples

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_samples.async_list_samples(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSamples")
        )
        input_: capo_device_farm.types.list_samples_request.ListSamplesRequest = {
            "arn": arn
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

    async def iter_list_samples(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.sample.Sample]":
        _token = next_token
        while True:
            _response = await self.list_samples(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("samples",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_suites(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_suites_result.ListSuitesResult":
        """<p>Gets information about test suites for a given job.</p>

        Args:
            arn (str): <p>The job's Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about suites
            The following example returns information about suites, given a specific Device Farm job.

            >>> await client.list_suites(arn='arn:aws:devicefarm:us-west-2:123456789101:job:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_suites_request.ListSuitesRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_suites_result.ListSuitesResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_suites

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_suites.async_list_suites(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSuites")
        )
        input_: capo_device_farm.types.list_suites_request.ListSuitesRequest = {
            "arn": arn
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

    async def iter_list_suites(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.suite.Suite]":
        _token = next_token
        while True:
            _response = await self.list_suites(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("suites",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>List the tags for an AWS Device Farm resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource or resources for which to list tags. You can associate tags with the following Device Farm resources: <code>PROJECT</code>, <code>TESTGRID_PROJECT</code>, <code>RUN</code>, <code>NETWORK_PROFILE</code>, <code>INSTANCE_PROFILE</code>, <code>DEVICE_INSTANCE</code>, <code>SESSION</code>, <code>DEVICE_POOL</code>, <code>DEVICE</code>, and <code>VPCE_CONFIGURATION</code>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.tag_operation_exception.TagOperationException: <p>The operation was not successful. Try again.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_device_farm.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_test_grid_projects(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_test_grid_projects_result.ListTestGridProjectsResult":
        """<p>Gets a list of all Selenium testing projects in your account.</p>

        Args:
            max_result (int, optional): <p>Return no more than this number of results.</p>
            next_token (str, optional): <p>From a response, used to continue a paginated listing. </p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_test_grid_projects_request.ListTestGridProjectsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_test_grid_projects_result.ListTestGridProjectsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_test_grid_projects

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_test_grid_projects.async_list_test_grid_projects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestGridProjects")
        )
        input_: capo_device_farm.types.list_test_grid_projects_request.ListTestGridProjectsRequest = {}
        if max_result is not None:
            input_["max_result"] = max_result
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_test_grid_projects(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.list_test_grid_projects_result.ListTestGridProjectsResult]":
        _token = next_token
        while True:
            _response = await self.list_test_grid_projects(
                config_overrides=config_overrides,
                max_result=max_result,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_grid_session_actions(
        self,
        *,
        session_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_test_grid_session_actions_result.ListTestGridSessionActionsResult":
        """<p>Returns a list of the actions taken in a <a>TestGridSession</a>.</p>

        Args:
            session_arn (str): <p>The ARN of the session to retrieve.</p>
            max_result (int, optional): <p>The maximum number of sessions to return per response.</p>
            next_token (str, optional): <p>Pagination token.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_test_grid_session_actions_request.ListTestGridSessionActionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_test_grid_session_actions_result.ListTestGridSessionActionsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_test_grid_session_actions

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_test_grid_session_actions.async_list_test_grid_session_actions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestGridSessionActions")
        )
        input_: capo_device_farm.types.list_test_grid_session_actions_request.ListTestGridSessionActionsRequest = {
            "session_arn": session_arn
        }
        if max_result is not None:
            input_["max_result"] = max_result
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_test_grid_session_actions(
        self,
        *,
        session_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.list_test_grid_session_actions_result.ListTestGridSessionActionsResult]":
        _token = next_token
        while True:
            _response = await self.list_test_grid_session_actions(
                config_overrides=config_overrides,
                session_arn=session_arn,
                max_result=max_result,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_grid_session_artifacts(
        self,
        *,
        session_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional[
            "capo_device_farm.types.test_grid_session_artifact_category.TestGridSessionArtifactCategory"
        ] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_test_grid_session_artifacts_result.ListTestGridSessionArtifactsResult":
        """<p>Retrieves a list of artifacts created during the session.</p>

        Args:
            session_arn (str): <p>The ARN of a <a>TestGridSession</a>. </p>
            type (capo_device_farm.types.test_grid_session_artifact_category.TestGridSessionArtifactCategory, optional): <p>Limit results to a specified type of artifact.</p>
            max_result (int, optional): <p>The maximum number of results to be returned by a request.</p>
            next_token (str, optional): <p>Pagination token.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_test_grid_session_artifacts_request.ListTestGridSessionArtifactsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_test_grid_session_artifacts_result.ListTestGridSessionArtifactsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_test_grid_session_artifacts

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_test_grid_session_artifacts.async_list_test_grid_session_artifacts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.list_test_grid_session_artifacts_result.ListTestGridSessionArtifactsResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.list_test_grid_session_artifacts_result

            return capo_device_farm.types.list_test_grid_session_artifacts_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListTestGridSessionArtifacts", redact_output=_redact_output
            ),
        )
        input_: capo_device_farm.types.list_test_grid_session_artifacts_request.ListTestGridSessionArtifactsRequest = {
            "session_arn": session_arn
        }
        if type is not None:
            input_["type"] = type
        if max_result is not None:
            input_["max_result"] = max_result
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_test_grid_session_artifacts(
        self,
        *,
        session_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional[
            "capo_device_farm.types.test_grid_session_artifact_category.TestGridSessionArtifactCategory"
        ] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.list_test_grid_session_artifacts_result.ListTestGridSessionArtifactsResult]":
        _token = next_token
        while True:
            _response = await self.list_test_grid_session_artifacts(
                config_overrides=config_overrides,
                session_arn=session_arn,
                type=type,
                max_result=max_result,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_test_grid_sessions(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        status: Optional[
            "capo_device_farm.types.test_grid_session_status.TestGridSessionStatus"
        ] = None,
        creation_time_after: Optional[
            "capo_device_farm.types.date_time.DateTime"
        ] = None,
        creation_time_before: Optional[
            "capo_device_farm.types.date_time.DateTime"
        ] = None,
        end_time_after: Optional["capo_device_farm.types.date_time.DateTime"] = None,
        end_time_before: Optional["capo_device_farm.types.date_time.DateTime"] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_test_grid_sessions_result.ListTestGridSessionsResult":
        """<p>Retrieves a list of sessions for a <a>TestGridProject</a>.</p>

        Args:
            project_arn (str): <p>ARN of a <a>TestGridProject</a>.</p>
            status (capo_device_farm.types.test_grid_session_status.TestGridSessionStatus, optional): <p>Return only sessions in this state.</p>
            creation_time_after (datetime.datetime, optional): <p>Return only sessions created after this time.</p>
            creation_time_before (datetime.datetime, optional): <p>Return only sessions created before this time.</p>
            end_time_after (datetime.datetime, optional): <p>Return only sessions that ended after this time.</p>
            end_time_before (datetime.datetime, optional): <p>Return only sessions that ended before this time.</p>
            max_result (int, optional): <p>Return only this many results at a time.</p>
            next_token (str, optional): <p>Pagination token.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_test_grid_sessions_request.ListTestGridSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_test_grid_sessions_result.ListTestGridSessionsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_test_grid_sessions

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_test_grid_sessions.async_list_test_grid_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTestGridSessions")
        )
        input_: capo_device_farm.types.list_test_grid_sessions_request.ListTestGridSessionsRequest = {
            "project_arn": project_arn
        }
        if status is not None:
            input_["status"] = status
        if creation_time_after is not None:
            input_["creation_time_after"] = creation_time_after
        if creation_time_before is not None:
            input_["creation_time_before"] = creation_time_before
        if end_time_after is not None:
            input_["end_time_after"] = end_time_after
        if end_time_before is not None:
            input_["end_time_before"] = end_time_before
        if max_result is not None:
            input_["max_result"] = max_result
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_test_grid_sessions(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        status: Optional[
            "capo_device_farm.types.test_grid_session_status.TestGridSessionStatus"
        ] = None,
        creation_time_after: Optional[
            "capo_device_farm.types.date_time.DateTime"
        ] = None,
        creation_time_before: Optional[
            "capo_device_farm.types.date_time.DateTime"
        ] = None,
        end_time_after: Optional["capo_device_farm.types.date_time.DateTime"] = None,
        end_time_before: Optional["capo_device_farm.types.date_time.DateTime"] = None,
        max_result: Optional["capo_device_farm.types.max_page_size.MaxPageSize"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.list_test_grid_sessions_result.ListTestGridSessionsResult]":
        _token = next_token
        while True:
            _response = await self.list_test_grid_sessions(
                config_overrides=config_overrides,
                project_arn=project_arn,
                status=status,
                creation_time_after=creation_time_after,
                creation_time_before=creation_time_before,
                end_time_after=end_time_after,
                end_time_before=end_time_before,
                max_result=max_result,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tests(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_tests_result.ListTestsResult":
        """<p>Gets information about tests in a given test suite.</p>

        Args:
            arn (str): <p>The test suite's Amazon Resource Name (ARN).</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about tests
            The following example returns information about tests, given a specific Device Farm project.

            >>> await client.list_tests(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_tests_request.ListTestsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_tests_result.ListTestsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_tests

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_tests.async_list_tests(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTests")
        )
        input_: capo_device_farm.types.list_tests_request.ListTestsRequest = {
            "arn": arn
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

    async def iter_list_tests(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.test.Test]":
        _token = next_token
        while True:
            _response = await self.list_tests(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("tests",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_unique_problems(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_unique_problems_result.ListUniqueProblemsResult":
        """<p>Gets information about unique problems, such as exceptions or crashes.</p> <p>Unique problems are defined as a single instance of an error across a run, job, or suite. For example, if a call in your application consistently raises an exception (<code>OutOfBoundsException in MyActivity.java:386</code>), <code>ListUniqueProblems</code> returns a single entry instead of many individual entries for that exception.</p>

        Args:
            arn (str): <p>The unique problems' ARNs.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about unique problems
            The following example returns information about unique problems, given a specific Device Farm project.

            >>> await client.list_unique_problems(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_unique_problems_request.ListUniqueProblemsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_unique_problems_result.ListUniqueProblemsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_unique_problems

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_unique_problems.async_list_unique_problems(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListUniqueProblems")
        )
        input_: capo_device_farm.types.list_unique_problems_request.ListUniqueProblemsRequest = {
            "arn": arn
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

    async def iter_list_unique_problems(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[tuple[capo_device_farm.types.execution_result.ExecutionResult, capo_device_farm.types.unique_problems.UniqueProblems]]":
        _token = next_token
        while True:
            _response = await self.list_unique_problems(
                config_overrides=config_overrides,
                arn=arn,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("unique_problems",))
            for _k, _v in (_page or {}).items():
                yield (_k, _v)
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_uploads(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional["capo_device_farm.types.upload_type.UploadType"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_uploads_result.ListUploadsResult":
        """<p>Gets information about uploads, given an AWS Device Farm project ARN.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to list uploads.</p>
            type (capo_device_farm.types.upload_type.UploadType, optional): <p>The type of upload.</p> <p>Must be one of the following values:</p> <ul> <li> <p>ANDROID_APP</p> </li> <li> <p>IOS_APP</p> </li> <li> <p>WEB_APP</p> </li> <li> <p>EXTERNAL_DATA</p> </li> <li> <p>APPIUM_JAVA_JUNIT_TEST_PACKAGE</p> </li> <li> <p>APPIUM_JAVA_TESTNG_TEST_PACKAGE</p> </li> <li> <p>APPIUM_PYTHON_TEST_PACKAGE</p> </li> <li> <p>APPIUM_NODE_TEST_PACKAGE</p> </li> <li> <p>APPIUM_RUBY_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_PYTHON_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_NODE_TEST_PACKAGE</p> </li> <li> <p>APPIUM_WEB_RUBY_TEST_PACKAGE</p> </li> <li> <p>INSTRUMENTATION_TEST_PACKAGE</p> </li> <li> <p>XCTEST_TEST_PACKAGE</p> </li> <li> <p>XCTEST_UI_TEST_PACKAGE</p> </li> <li> <p>APPIUM_JAVA_JUNIT_TEST_SPEC</p> </li> <li> <p>APPIUM_JAVA_TESTNG_TEST_SPEC</p> </li> <li> <p>APPIUM_PYTHON_TEST_SPEC</p> </li> <li> <p>APPIUM_NODE_TEST_SPEC</p> </li> <li> <p> APPIUM_RUBY_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_JAVA_JUNIT_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_JAVA_TESTNG_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_PYTHON_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_NODE_TEST_SPEC</p> </li> <li> <p>APPIUM_WEB_RUBY_TEST_SPEC</p> </li> <li> <p>INSTRUMENTATION_TEST_SPEC</p> </li> <li> <p>XCTEST_UI_TEST_SPEC</p> </li> </ul>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about uploads
            The following example returns information about uploads, given a specific Device Farm project.

            >>> await client.list_uploads(arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', next_token='RW5DdDJkMWYwZjM2MzM2VHVpOHJIUXlDUXlhc2QzRGViYnc9SEXAMPLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_uploads_request.ListUploadsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_uploads_result.ListUploadsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_uploads

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_uploads.async_list_uploads(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.list_uploads_result.ListUploadsResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.list_uploads_result

            return capo_device_farm.types.list_uploads_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListUploads", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.list_uploads_request.ListUploadsRequest = {
            "arn": arn
        }
        if type is not None:
            input_["type"] = type
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_uploads(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        type: Optional["capo_device_farm.types.upload_type.UploadType"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_device_farm.types.upload.Upload]":
        _token = next_token
        while True:
            _response = await self.list_uploads(
                config_overrides=config_overrides,
                arn=arn,
                type=type,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("uploads",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_vpce_configurations(
        self,
        *,
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        max_results: Optional["capo_device_farm.types.integer.Integer"] = None,
        next_token: Optional[
            "capo_device_farm.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_device_farm.types.list_vpce_configurations_result.ListVPCEConfigurationsResult":
        """<p>Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account.</p>

        Args:
            max_results (int, optional): <p>An integer that specifies the maximum number of items you want to return in the API response.</p>
            next_token (str, optional): <p>An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.list_vpce_configurations_request.ListVPCEConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.list_vpce_configurations_result.ListVPCEConfigurationsResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.list_vpce_configurations

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.list_vpce_configurations.async_list_vpce_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVPCEConfigurations")
        )
        input_: capo_device_farm.types.list_vpce_configurations_request.ListVPCEConfigurationsRequest = {}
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

    async def purchase_offering(
        self,
        *,
        offering_id: "capo_device_farm.types.offering_identifier.OfferingIdentifier",
        quantity: "capo_device_farm.types.integer.Integer",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        offering_promotion_id: Optional[
            "capo_device_farm.types.offering_promotion_identifier.OfferingPromotionIdentifier"
        ] = None,
    ) -> "capo_device_farm.types.purchase_offering_result.PurchaseOfferingResult":
        """<p>Immediately purchases offerings for an AWS account. Offerings renew with the latest total purchased quantity for an offering, unless the renewal was overridden. The API returns a <code>NotEligible</code> error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a>.</p>

        Args:
            offering_id (str): <p>The ID of the offering.</p>
            quantity (int): <p>The number of device slots to purchase in an offering request.</p>
            offering_promotion_id (str, optional): <p>The ID of the offering promotion to be applied to the purchase.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.purchase_offering_request.PurchaseOfferingRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.purchase_offering_result.PurchaseOfferingResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.purchase_offering

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.purchase_offering.async_purchase_offering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PurchaseOffering")
        )
        input_: capo_device_farm.types.purchase_offering_request.PurchaseOfferingRequest = {
            "offering_id": offering_id,
            "quantity": quantity,
        }
        if offering_promotion_id is not None:
            input_["offering_promotion_id"] = offering_promotion_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def renew_offering(
        self,
        *,
        offering_id: "capo_device_farm.types.offering_identifier.OfferingIdentifier",
        quantity: "capo_device_farm.types.integer.Integer",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.renew_offering_result.RenewOfferingResult":
        """<p>Explicitly sets the quantity of devices to renew for an offering, starting from the <code>effectiveDate</code> of the next period. The API returns a <code>NotEligible</code> error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a>.</p>

        Args:
            offering_id (str): <p>The ID of a request to renew an offering.</p>
            quantity (int): <p>The quantity requested in an offering renewal.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_eligible_exception.NotEligibleException: <p>Exception gets thrown when a user is not eligible to perform the specified transaction.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.renew_offering_request.RenewOfferingRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.renew_offering_result.RenewOfferingResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.renew_offering

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.renew_offering.async_renew_offering(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RenewOffering")
        )
        input_: capo_device_farm.types.renew_offering_request.RenewOfferingRequest = {
            "offering_id": offering_id,
            "quantity": quantity,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def schedule_run(
        self,
        *,
        project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        test: "capo_device_farm.types.schedule_run_test.ScheduleRunTest",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        app_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        device_pool_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        device_selection_configuration: Optional[
            "capo_device_farm.types.device_selection_configuration.DeviceSelectionConfiguration"
        ] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        configuration: Optional[
            "capo_device_farm.types.schedule_run_configuration.ScheduleRunConfiguration"
        ] = None,
        execution_configuration: Optional[
            "capo_device_farm.types.execution_configuration.ExecutionConfiguration"
        ] = None,
    ) -> "capo_device_farm.types.schedule_run_result.ScheduleRunResult":
        """<p>Schedules a run.</p>

        Args:
            project_arn (str): <p>The ARN of the project for the run to be scheduled.</p>
            app_arn (str, optional): <p>The ARN of an application package to run tests against, created with <a>CreateUpload</a>. See <a>ListUploads</a>.</p>
            device_pool_arn (str, optional): <p>The ARN of the device pool for the run to be scheduled.</p>
            device_selection_configuration (capo_device_farm.types.device_selection_configuration.DeviceSelectionConfiguration, optional): <p>The filter criteria used to dynamically select a set of devices for a test run and the maximum number of devices to be included in the run.</p> <p>Either <b> <code>devicePoolArn</code> </b> or <b> <code>deviceSelectionConfiguration</code> </b> is required in a request.</p> <note> <p>If the filters select devices by attribute and do not include a <code>DEVICE_TYPE</code> filter, only physical devices are selected. If the filters select devices by ARN, the run uses the devices you list.</p> </note>
            name (str, optional): <p>The name for the run to be scheduled.</p>
            test (capo_device_farm.types.schedule_run_test.ScheduleRunTest): <p>Information about the test for the run to be scheduled.</p>
            configuration (capo_device_farm.types.schedule_run_configuration.ScheduleRunConfiguration, optional): <p>Information about the settings for the run to be scheduled.</p>
            execution_configuration (capo_device_farm.types.execution_configuration.ExecutionConfiguration, optional): <p>Specifies configuration information about a test run, such as the execution timeout (in minutes).</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.idempotency_exception.IdempotencyException: <p>An entity with the same name already exists.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To schedule a test run
            The following example schedules a test run named MyRun.

            >>> await client.schedule_run(project_arn='arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456', device_pool_arn='arn:aws:devicefarm:us-west-2:123456789101:pool:EXAMPLE-GUID-123-456', name='MyRun', test={'type': 'APPIUM_JAVA_JUNIT', 'testPackageArn': 'arn:aws:devicefarm:us-west-2:123456789101:test:EXAMPLE-GUID-123-456'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.schedule_run_request.ScheduleRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.schedule_run_result.ScheduleRunResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.schedule_run

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.schedule_run.async_schedule_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.schedule_run_result.ScheduleRunResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.schedule_run_result

            return capo_device_farm.types.schedule_run_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ScheduleRun", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.schedule_run_request.ScheduleRunRequest = {
            "project_arn": project_arn,
            "test": test,
        }
        if app_arn is not None:
            input_["app_arn"] = app_arn
        if device_pool_arn is not None:
            input_["device_pool_arn"] = device_pool_arn
        if device_selection_configuration is not None:
            input_["device_selection_configuration"] = device_selection_configuration
        if name is not None:
            input_["name"] = name
        if configuration is not None:
            input_["configuration"] = configuration
        if execution_configuration is not None:
            input_["execution_configuration"] = execution_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_job(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.stop_job_result.StopJobResult":
        """<p>Initiates a stop request for the current job. AWS Device Farm immediately stops the job on the device where tests have not started. You are not billed for this device. On the device where tests have started, setup suite and teardown suite tests run to completion on the device. You are billed for setup, teardown, and any tests that were in progress or already completed.</p>

        Args:
            arn (str): <p>Represents the Amazon Resource Name (ARN) of the Device Farm job to stop.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.stop_job_request.StopJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.stop_job_result.StopJobResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.stop_job

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.stop_job.async_stop_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.stop_job_result.StopJobResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.stop_job_result

            return capo_device_farm.types.stop_job_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopJob", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.stop_job_request.StopJobRequest = {"arn": arn}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_remote_access_session(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.stop_remote_access_session_result.StopRemoteAccessSessionResult":
        """<p>Ends a specified remote access session.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the remote access session to stop.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.stop_remote_access_session_request.StopRemoteAccessSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.stop_remote_access_session_result.StopRemoteAccessSessionResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.stop_remote_access_session

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.stop_remote_access_session.async_stop_remote_access_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.stop_remote_access_session_result.StopRemoteAccessSessionResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.stop_remote_access_session_result

            return capo_device_farm.types.stop_remote_access_session_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StopRemoteAccessSession", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.stop_remote_access_session_request.StopRemoteAccessSessionRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_run(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.stop_run_result.StopRunResult":
        """<p>Initiates a stop request for the current test run. AWS Device Farm immediately stops the run on devices where tests have not started. You are not billed for these devices. On devices where tests have started executing, setup suite and teardown suite tests run to completion on those devices. You are billed for setup, teardown, and any tests that were in progress or already completed.</p>

        Args:
            arn (str): <p>Represents the Amazon Resource Name (ARN) of the Device Farm run to stop.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To stop a test run
            The following example stops a specific test run.

            >>> await client.stop_run(arn='arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.stop_run_request.StopRunRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.stop_run_result.StopRunResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.stop_run

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.stop_run.async_stop_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.stop_run_result.StopRunResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.stop_run_result

            return capo_device_farm.types.stop_run_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopRun", redact_output=_redact_output)
        )
        input_: capo_device_farm.types.stop_run_request.StopRunRequest = {"arn": arn}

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
        resource_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        tags: "capo_device_farm.types.tag_list.TagList",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.tag_resource_response.TagResourceResponse":
        """<p>Associates the specified tags to a resource with the specified <code>resourceArn</code>. If existing tags on a resource are not specified in the request parameters, they are not changed. When a resource is deleted, the tags associated with that resource are also deleted.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource or resources to which to add tags. You can associate tags with the following Device Farm resources: <code>PROJECT</code>, <code>TESTGRID_PROJECT</code>, <code>RUN</code>, <code>NETWORK_PROFILE</code>, <code>INSTANCE_PROFILE</code>, <code>DEVICE_INSTANCE</code>, <code>SESSION</code>, <code>DEVICE_POOL</code>, <code>DEVICE</code>, and <code>VPCE_CONFIGURATION</code>.</p>
            tags (list[capo_device_farm.types.tag.Tag]): <p>The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character length of 128 characters. Tag values can have a maximum length of 256 characters.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.tag_operation_exception.TagOperationException: <p>The operation was not successful. Try again.</p>
            capo_device_farm.errors.tag_policy_exception.TagPolicyException: <p>The request doesn't comply with the AWS Identity and Access Management (IAM) tag policy. Correct your request and then retry it.</p>
            capo_device_farm.errors.too_many_tags_exception.TooManyTagsException: <p>The list of tags on the repository is over the limit. The maximum number of tags that can be applied to a repository is 50. </p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_device_farm._operations.device_farm_20150623.tag_resource

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_device_farm.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        tag_keys: "capo_device_farm.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
    ) -> "capo_device_farm.types.untag_resource_response.UntagResourceResponse":
        """<p>Deletes the specified tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource or resources from which to delete tags. You can associate tags with the following Device Farm resources: <code>PROJECT</code>, <code>TESTGRID_PROJECT</code>, <code>RUN</code>, <code>NETWORK_PROFILE</code>, <code>INSTANCE_PROFILE</code>, <code>DEVICE_INSTANCE</code>, <code>SESSION</code>, <code>DEVICE_POOL</code>, <code>DEVICE</code>, and <code>VPCE_CONFIGURATION</code>.</p>
            tag_keys (list[str]): <p>The keys of the tags to be removed.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.tag_operation_exception.TagOperationException: <p>The operation was not successful. Try again.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_device_farm._operations.device_farm_20150623.untag_resource

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_device_farm.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_device_instance(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        profile_arn: Optional[
            "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
        ] = None,
        labels: Optional[
            "capo_device_farm.types.instance_labels.InstanceLabels"
        ] = None,
    ) -> "capo_device_farm.types.update_device_instance_result.UpdateDeviceInstanceResult":
        """<p>Updates information about a private device instance.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the device instance.</p>
            profile_arn (str, optional): <p>The ARN of the profile that you want to associate with the device instance.</p>
            labels (list[str], optional): <p>An array of strings that you want to associate with the device instance.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_device_instance_request.UpdateDeviceInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_device_instance_result.UpdateDeviceInstanceResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_device_instance

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_device_instance.async_update_device_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDeviceInstance")
        )
        input_: capo_device_farm.types.update_device_instance_request.UpdateDeviceInstanceRequest = {
            "arn": arn
        }
        if profile_arn is not None:
            input_["profile_arn"] = profile_arn
        if labels is not None:
            input_["labels"] = labels

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_device_pool(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        rules: Optional["capo_device_farm.types.rules.Rules"] = None,
        max_devices: Optional["capo_device_farm.types.integer.Integer"] = None,
        clear_max_devices: Optional["capo_device_farm.types.boolean.Boolean"] = None,
    ) -> "capo_device_farm.types.update_device_pool_result.UpdateDevicePoolResult":
        """<p>Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. Rule updates are all-or-nothing, meaning they can only be updated as a whole (or not at all).</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the Device Farm device pool to update.</p>
            name (str, optional): <p>A string that represents the name of the device pool to update.</p>
            description (str, optional): <p>A description of the device pool to update.</p>
            rules (list[capo_device_farm.types.rule.Rule], optional): <p>Represents the rules to modify for the device pool. Updating rules is optional. If you update rules for your request, the update replaces the existing rules.</p> <note> <p>A device pool contains either physical devices or virtual devices, but not both. If you define the pool with attribute rules and those rules do not include a <code>DEVICE_TYPE</code> rule, the pool contains only physical devices. If you define the pool by listing device ARNs, the pool contains the devices you list.</p> </note>
            max_devices (int, optional): <p>The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available and that meet the criteria that you assign for the <code>rules</code> parameter. Depending on how many devices meet these constraints, your device pool might contain fewer devices than the value for this parameter.</p> <p>By specifying the maximum number of devices, you can control the costs that you incur by running tests.</p> <p>If you use this parameter in your request, you cannot use the <code>clearMaxDevices</code> parameter in the same request.</p>
            clear_max_devices (bool, optional): <p>Sets whether the <code>maxDevices</code> parameter applies to your device pool. If you set this parameter to <code>true</code>, the <code>maxDevices</code> parameter does not apply, and Device Farm does not limit the number of devices that it adds to your device pool. In this case, Device Farm adds all available devices that meet the criteria specified in the <code>rules</code> parameter.</p> <p>If you use this parameter in your request, you cannot use the <code>maxDevices</code> parameter in the same request.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update a device pool
            The following example updates the specified device pool with a new name and description. It also enables remote access of devices in the device pool.

            >>> await client.update_device_pool(arn='arn:aws:devicefarm:us-west-2::devicepool:082d10e5-d7d7-48a5-ba5c-12345EXAMPLE', name='NewName', description='NewDescription', rules=[{'attribute': 'REMOTE_ACCESS_ENABLED', 'operator': 'EQUALS', 'value': 'True'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_device_pool_request.UpdateDevicePoolRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_device_pool_result.UpdateDevicePoolResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_device_pool

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_device_pool.async_update_device_pool(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDevicePool")
        )
        input_: capo_device_farm.types.update_device_pool_request.UpdateDevicePoolRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if rules is not None:
            input_["rules"] = rules
        if max_devices is not None:
            input_["max_devices"] = max_devices
        if clear_max_devices is not None:
            input_["clear_max_devices"] = clear_max_devices

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_instance_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        package_cleanup: Optional["capo_device_farm.types.boolean.Boolean"] = None,
        exclude_app_packages_from_cleanup: Optional[
            "capo_device_farm.types.package_ids.PackageIds"
        ] = None,
        reboot_after_use: Optional["capo_device_farm.types.boolean.Boolean"] = None,
    ) -> "capo_device_farm.types.update_instance_profile_result.UpdateInstanceProfileResult":
        """<p>Updates information about an existing private device instance profile.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the instance profile.</p>
            name (str, optional): <p>The updated name for your instance profile.</p>
            description (str, optional): <p>The updated description for your instance profile.</p>
            package_cleanup (bool, optional): <p>The updated choice for whether you want to specify package cleanup. The default value is <code>false</code> for private devices.</p>
            exclude_app_packages_from_cleanup (list[str], optional): <p>An array of strings that specifies the list of app packages that should not be cleaned up from the device after a test run is over.</p> <p>The list of packages is only considered if you set <code>packageCleanup</code> to <code>true</code>.</p>
            reboot_after_use (bool, optional): <p>The updated choice for whether you want to reboot the device after use. The default value is <code>true</code>.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_instance_profile_request.UpdateInstanceProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_instance_profile_result.UpdateInstanceProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_instance_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_instance_profile.async_update_instance_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateInstanceProfile")
        )
        input_: capo_device_farm.types.update_instance_profile_request.UpdateInstanceProfileRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if package_cleanup is not None:
            input_["package_cleanup"] = package_cleanup
        if exclude_app_packages_from_cleanup is not None:
            input_["exclude_app_packages_from_cleanup"] = (
                exclude_app_packages_from_cleanup
            )
        if reboot_after_use is not None:
            input_["reboot_after_use"] = reboot_after_use

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_network_profile(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        description: Optional["capo_device_farm.types.message.Message"] = None,
        type: Optional[
            "capo_device_farm.types.network_profile_type.NetworkProfileType"
        ] = None,
        uplink_bandwidth_bits: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_bandwidth_bits: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_delay_ms: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_delay_ms: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_jitter_ms: Optional["capo_device_farm.types.long.Long"] = None,
        downlink_jitter_ms: Optional["capo_device_farm.types.long.Long"] = None,
        uplink_loss_percent: Optional[
            "capo_device_farm.types.percent_integer.PercentInteger"
        ] = None,
        downlink_loss_percent: Optional[
            "capo_device_farm.types.percent_integer.PercentInteger"
        ] = None,
    ) -> "capo_device_farm.types.update_network_profile_result.UpdateNetworkProfileResult":
        """<p>Updates the network profile.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project for which you want to update network profile settings.</p>
            name (str, optional): <p>The name of the network profile about which you are returning information.</p>
            description (str, optional): <p>The description of the network profile about which you are returning information.</p>
            type (capo_device_farm.types.network_profile_type.NetworkProfileType, optional): <p>The type of network profile to return information about. Valid values are listed here.</p>
            uplink_bandwidth_bits (int, optional): <p>The data throughput rate in bits per second, as an integer from 0 to 104857600.</p>
            downlink_bandwidth_bits (int, optional): <p>The data throughput rate in bits per second, as an integer from 0 to 104857600.</p>
            uplink_delay_ms (int, optional): <p>Delay time for all packets to destination in milliseconds as an integer from 0 to 2000.</p>
            downlink_delay_ms (int, optional): <p>Delay time for all packets to destination in milliseconds as an integer from 0 to 2000.</p>
            uplink_jitter_ms (int, optional): <p>Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000.</p>
            downlink_jitter_ms (int, optional): <p>Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000.</p>
            uplink_loss_percent (int, optional): <p>Proportion of transmitted packets that fail to arrive from 0 to 100 percent.</p>
            downlink_loss_percent (int, optional): <p>Proportion of received packets that fail to arrive from 0 to 100 percent.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_network_profile_request.UpdateNetworkProfileRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_network_profile_result.UpdateNetworkProfileResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_network_profile

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_network_profile.async_update_network_profile(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateNetworkProfile")
        )
        input_: capo_device_farm.types.update_network_profile_request.UpdateNetworkProfileRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if type is not None:
            input_["type"] = type
        if uplink_bandwidth_bits is not None:
            input_["uplink_bandwidth_bits"] = uplink_bandwidth_bits
        if downlink_bandwidth_bits is not None:
            input_["downlink_bandwidth_bits"] = downlink_bandwidth_bits
        if uplink_delay_ms is not None:
            input_["uplink_delay_ms"] = uplink_delay_ms
        if downlink_delay_ms is not None:
            input_["downlink_delay_ms"] = downlink_delay_ms
        if uplink_jitter_ms is not None:
            input_["uplink_jitter_ms"] = uplink_jitter_ms
        if downlink_jitter_ms is not None:
            input_["downlink_jitter_ms"] = downlink_jitter_ms
        if uplink_loss_percent is not None:
            input_["uplink_loss_percent"] = uplink_loss_percent
        if downlink_loss_percent is not None:
            input_["downlink_loss_percent"] = downlink_loss_percent

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_project(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        default_job_timeout_minutes: Optional[
            "capo_device_farm.types.job_timeout_minutes.JobTimeoutMinutes"
        ] = None,
        vpc_config: Optional["capo_device_farm.types.vpc_config.VpcConfig"] = None,
        environment_variables: Optional[
            "capo_device_farm.types.environment_variables.EnvironmentVariables"
        ] = None,
        execution_role_arn: Optional[
            "capo_device_farm.types.amazon_role_resource_name.AmazonRoleResourceName"
        ] = None,
    ) -> "capo_device_farm.types.update_project_result.UpdateProjectResult":
        """<p>Modifies the specified project name, given the project ARN and a new name.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the project whose name to update.</p>
            name (str, optional): <p>A string that represents the new name of the project that you are updating.</p>
            default_job_timeout_minutes (int, optional): <p>The number of minutes a test run in the project executes before it times out.</p>
            vpc_config (capo_device_farm.types.vpc_config.VpcConfig, optional): <p>The VPC security groups and subnets that are attached to a project.</p>
            environment_variables (list[capo_device_farm.types.environment_variable.EnvironmentVariable], optional): <p> A set of environment variables which are used by default for all runs in the project. These environment variables are applied to the test run during the execution of a test spec file. </p> <p> For more information about using test spec files, please see <a href="https://docs.aws.amazon.com/devicefarm/latest/developerguide/custom-test-environments.html">Custom test environments </a> in <i>AWS Device Farm.</i> </p>
            execution_role_arn (str, optional): <p>An IAM role to be assumed by the test host for all runs in the project.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_project_request.UpdateProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_project_result.UpdateProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_project.async_update_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProject")
        )
        input_: capo_device_farm.types.update_project_request.UpdateProjectRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if default_job_timeout_minutes is not None:
            input_["default_job_timeout_minutes"] = default_job_timeout_minutes
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables
        if execution_role_arn is not None:
            input_["execution_role_arn"] = execution_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_test_grid_project(
        self,
        *,
        project_arn: "capo_device_farm.types.device_farm_arn.DeviceFarmArn",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.resource_name.ResourceName"] = None,
        description: Optional[
            "capo_device_farm.types.resource_description.ResourceDescription"
        ] = None,
        vpc_config: Optional[
            "capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig"
        ] = None,
    ) -> "capo_device_farm.types.update_test_grid_project_result.UpdateTestGridProjectResult":
        """<p>Change details of a project.</p>

        Args:
            project_arn (str): <p>ARN of the project to update.</p>
            name (str, optional): <p>Human-readable name for the project.</p>
            description (str, optional): <p>Human-readable description for the project.</p>
            vpc_config (capo_device_farm.types.test_grid_vpc_config.TestGridVpcConfig, optional): <p>The VPC security groups and subnets that are attached to a project.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.internal_service_exception.InternalServiceException: <p>An internal exception was raised in the service. Contact <a href="mailto:aws-devicefarm-support@amazon.com">aws-devicefarm-support@amazon.com</a> if you see this error. </p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_test_grid_project_request.UpdateTestGridProjectRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_test_grid_project_result.UpdateTestGridProjectResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_test_grid_project

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_test_grid_project.async_update_test_grid_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTestGridProject")
        )
        input_: capo_device_farm.types.update_test_grid_project_request.UpdateTestGridProjectRequest = {
            "project_arn": project_arn
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_upload(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        name: Optional["capo_device_farm.types.name.Name"] = None,
        content_type: Optional[
            "capo_device_farm.types.content_type.ContentType"
        ] = None,
        edit_content: Optional["capo_device_farm.types.boolean.Boolean"] = None,
    ) -> "capo_device_farm.types.update_upload_result.UpdateUploadResult":
        """<p>Updates an uploaded test spec.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the uploaded test spec.</p>
            name (str, optional): <p>The upload's test spec file name. The name must not contain any forward slashes (/). The test spec file name must end with the <code>.yaml</code> or <code>.yml</code> file extension.</p>
            content_type (str, optional): <p>The upload's content type (for example, <code>application/x-yaml</code>).</p>
            edit_content (bool, optional): <p>Set to true if the YAML file has changed and must be updated. Otherwise, set to false.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.limit_exceeded_exception.LimitExceededException: <p>A limit was exceeded.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_upload_request.UpdateUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_upload_result.UpdateUploadResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_upload

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_upload.async_update_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_device_farm.types.update_upload_result.UpdateUploadResult",
        ) -> dict[str, Any]:
            import capo_device_farm.types.update_upload_result

            return capo_device_farm.types.update_upload_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateUpload", redact_output=_redact_output),
        )
        input_: capo_device_farm.types.update_upload_request.UpdateUploadRequest = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if content_type is not None:
            input_["content_type"] = content_type
        if edit_content is not None:
            input_["edit_content"] = edit_content

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_vpce_configuration(
        self,
        *,
        arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName",
        config_overrides: Optional[AsyncDeviceFarmClientConfig] = None,
        vpce_configuration_name: Optional[
            "capo_device_farm.types.vpce_configuration_name.VPCEConfigurationName"
        ] = None,
        vpce_service_name: Optional[
            "capo_device_farm.types.vpce_service_name.VPCEServiceName"
        ] = None,
        service_dns_name: Optional[
            "capo_device_farm.types.service_dns_name.ServiceDnsName"
        ] = None,
        vpce_configuration_description: Optional[
            "capo_device_farm.types.vpce_configuration_description.VPCEConfigurationDescription"
        ] = None,
    ) -> "capo_device_farm.types.update_vpce_configuration_result.UpdateVPCEConfigurationResult":
        """<p>Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to update.</p>
            vpce_configuration_name (str, optional): <p>The friendly name you give to your VPC endpoint configuration to manage your configurations more easily.</p>
            vpce_service_name (str, optional): <p>The name of the VPC endpoint service running in your AWS account that you want Device Farm to test.</p>
            service_dns_name (str, optional): <p>The DNS (domain) name used to connect to your private service in your VPC. The DNS name must not already be in use on the internet.</p>
            vpce_configuration_description (str, optional): <p>An optional description that provides details about your VPC endpoint configuration.</p>

        Raises:
            capo_device_farm.errors.argument_exception.ArgumentException: <p>An invalid argument was specified.</p>
            capo_device_farm.errors.invalid_operation_exception.InvalidOperationException: <p>There was an error with the update request, or you do not have sufficient permissions to update this VPC endpoint configuration.</p>
            capo_device_farm.errors.not_found_exception.NotFoundException: <p>The specified entity was not found.</p>
            capo_device_farm.errors.service_account_exception.ServiceAccountException: <p>There was a problem with the service account.</p>
            capo_device_farm.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_device_farm.types.update_vpce_configuration_request.UpdateVPCEConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_device_farm.types.update_vpce_configuration_result.UpdateVPCEConfigurationResult"
        ]:
            import capo_device_farm._operations.device_farm_20150623.update_vpce_configuration

            (
                output,
                http_response,
            ) = await capo_device_farm._operations.device_farm_20150623.update_vpce_configuration.async_update_vpce_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateVPCEConfiguration")
        )
        input_: capo_device_farm.types.update_vpce_configuration_request.UpdateVPCEConfigurationRequest = {
            "arn": arn
        }
        if vpce_configuration_name is not None:
            input_["vpce_configuration_name"] = vpce_configuration_name
        if vpce_service_name is not None:
            input_["vpce_service_name"] = vpce_service_name
        if service_dns_name is not None:
            input_["service_dns_name"] = service_dns_name
        if vpce_configuration_description is not None:
            input_["vpce_configuration_description"] = vpce_configuration_description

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
