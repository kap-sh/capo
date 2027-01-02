"""Generated from Smithy shape ``com.amazonaws.panorama#OmniCloudServiceLambda``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_panorama._auth._signers
import capo_panorama._auth._sigv4
from capo_panorama._auth._identity import Credentials
from capo_panorama._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_panorama._auth._zapros_handler import AuthMiddleware
from capo_panorama._pagination import resolve_path as _resolve_path
from capo_panorama._services._aws_config import aaws_config
from capo_panorama._services._pipeline import (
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
    import capo_panorama.types.application_instance_id
    import capo_panorama.types.application_instance_name
    import capo_panorama.types.boolean
    import capo_panorama.types.client_token
    import capo_panorama.types.create_application_instance_request
    import capo_panorama.types.create_application_instance_response
    import capo_panorama.types.create_job_for_devices_request
    import capo_panorama.types.create_job_for_devices_response
    import capo_panorama.types.create_node_from_template_job_request
    import capo_panorama.types.create_node_from_template_job_response
    import capo_panorama.types.create_package_import_job_request
    import capo_panorama.types.create_package_import_job_response
    import capo_panorama.types.create_package_request
    import capo_panorama.types.create_package_response
    import capo_panorama.types.default_runtime_context_device
    import capo_panorama.types.delete_device_request
    import capo_panorama.types.delete_device_response
    import capo_panorama.types.delete_package_request
    import capo_panorama.types.delete_package_response
    import capo_panorama.types.deregister_package_version_request
    import capo_panorama.types.deregister_package_version_response
    import capo_panorama.types.describe_application_instance_details_request
    import capo_panorama.types.describe_application_instance_details_response
    import capo_panorama.types.describe_application_instance_request
    import capo_panorama.types.describe_application_instance_response
    import capo_panorama.types.describe_device_job_request
    import capo_panorama.types.describe_device_job_response
    import capo_panorama.types.describe_device_request
    import capo_panorama.types.describe_device_response
    import capo_panorama.types.describe_node_from_template_job_request
    import capo_panorama.types.describe_node_from_template_job_response
    import capo_panorama.types.describe_node_request
    import capo_panorama.types.describe_node_response
    import capo_panorama.types.describe_package_import_job_request
    import capo_panorama.types.describe_package_import_job_response
    import capo_panorama.types.describe_package_request
    import capo_panorama.types.describe_package_response
    import capo_panorama.types.describe_package_version_request
    import capo_panorama.types.describe_package_version_response
    import capo_panorama.types.description
    import capo_panorama.types.device_aggregated_status
    import capo_panorama.types.device_id
    import capo_panorama.types.device_id_list
    import capo_panorama.types.device_job_config
    import capo_panorama.types.device_name
    import capo_panorama.types.job_id
    import capo_panorama.types.job_tags_list
    import capo_panorama.types.job_type
    import capo_panorama.types.list_application_instance_dependencies_request
    import capo_panorama.types.list_application_instance_dependencies_response
    import capo_panorama.types.list_application_instance_node_instances_request
    import capo_panorama.types.list_application_instance_node_instances_response
    import capo_panorama.types.list_application_instances_request
    import capo_panorama.types.list_application_instances_response
    import capo_panorama.types.list_devices_jobs_request
    import capo_panorama.types.list_devices_jobs_response
    import capo_panorama.types.list_devices_request
    import capo_panorama.types.list_devices_response
    import capo_panorama.types.list_devices_sort_by
    import capo_panorama.types.list_node_from_template_jobs_request
    import capo_panorama.types.list_node_from_template_jobs_response
    import capo_panorama.types.list_nodes_request
    import capo_panorama.types.list_nodes_response
    import capo_panorama.types.list_package_import_jobs_request
    import capo_panorama.types.list_package_import_jobs_response
    import capo_panorama.types.list_packages_request
    import capo_panorama.types.list_packages_response
    import capo_panorama.types.list_tags_for_resource_request
    import capo_panorama.types.list_tags_for_resource_response
    import capo_panorama.types.manifest_overrides_payload
    import capo_panorama.types.manifest_payload
    import capo_panorama.types.mark_latest_patch
    import capo_panorama.types.max_size25
    import capo_panorama.types.name_filter
    import capo_panorama.types.network_payload
    import capo_panorama.types.next_token
    import capo_panorama.types.node_category
    import capo_panorama.types.node_id
    import capo_panorama.types.node_name
    import capo_panorama.types.node_package_id
    import capo_panorama.types.node_package_name
    import capo_panorama.types.node_package_patch_version
    import capo_panorama.types.node_package_version
    import capo_panorama.types.node_signal_list
    import capo_panorama.types.package_import_job_input_config
    import capo_panorama.types.package_import_job_output_config
    import capo_panorama.types.package_import_job_type
    import capo_panorama.types.package_owner_account
    import capo_panorama.types.provision_device_request
    import capo_panorama.types.provision_device_response
    import capo_panorama.types.register_package_version_request
    import capo_panorama.types.register_package_version_response
    import capo_panorama.types.remove_application_instance_request
    import capo_panorama.types.remove_application_instance_response
    import capo_panorama.types.resource_arn
    import capo_panorama.types.runtime_role_arn
    import capo_panorama.types.signal_application_instance_node_instances_request
    import capo_panorama.types.signal_application_instance_node_instances_response
    import capo_panorama.types.sort_order
    import capo_panorama.types.status_filter
    import capo_panorama.types.tag_key_list
    import capo_panorama.types.tag_map
    import capo_panorama.types.tag_resource_request
    import capo_panorama.types.tag_resource_response
    import capo_panorama.types.template_parameters_map
    import capo_panorama.types.template_type
    import capo_panorama.types.token
    import capo_panorama.types.untag_resource_request
    import capo_panorama.types.untag_resource_response
    import capo_panorama.types.update_device_metadata_request
    import capo_panorama.types.update_device_metadata_response


class AsyncPanoramaClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncPanoramaClient:
    """A client for the ``Panorama`` service.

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
        self._config = AsyncPanoramaClientConfig(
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
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncPanoramaClientConfig = config_overrides or {}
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

    async def create_application_instance(
        self,
        *,
        manifest_payload: "capo_panorama.types.manifest_payload.ManifestPayload",
        default_runtime_context_device: "capo_panorama.types.default_runtime_context_device.DefaultRuntimeContextDevice",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        name: Optional[
            "capo_panorama.types.application_instance_name.ApplicationInstanceName"
        ] = None,
        description: Optional["capo_panorama.types.description.Description"] = None,
        manifest_overrides_payload: Optional[
            "capo_panorama.types.manifest_overrides_payload.ManifestOverridesPayload"
        ] = None,
        application_instance_id_to_replace: Optional[
            "capo_panorama.types.application_instance_id.ApplicationInstanceId"
        ] = None,
        runtime_role_arn: Optional[
            "capo_panorama.types.runtime_role_arn.RuntimeRoleArn"
        ] = None,
        tags: Optional["capo_panorama.types.tag_map.TagMap"] = None,
    ) -> "capo_panorama.types.create_application_instance_response.CreateApplicationInstanceResponse":
        """<p>Creates an application instance and deploys it to a device.</p>

        Args:
            name (str, optional): <p>A name for the application instance.</p>
            description (str, optional): <p>A description for the application instance.</p>
            manifest_payload (capo_panorama.types.manifest_payload.ManifestPayload): <p>The application's manifest document.</p>
            manifest_overrides_payload (capo_panorama.types.manifest_overrides_payload.ManifestOverridesPayload, optional): <p>Setting overrides for the application manifest.</p>
            application_instance_id_to_replace (str, optional): <p>The ID of an application instance to replace with the new instance.</p>
            runtime_role_arn (str, optional): <p>The ARN of a runtime role for the application instance.</p>
            default_runtime_context_device (str): <p>A device's ID.</p>
            tags (dict[str, str], optional): <p>Tags for the application instance.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a limit to be exceeded.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.create_application_instance_request.CreateApplicationInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.create_application_instance_response.CreateApplicationInstanceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.create_application_instance

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.create_application_instance.async_create_application_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplicationInstance")
        )
        input_: capo_panorama.types.create_application_instance_request.CreateApplicationInstanceRequest = {
            "manifest_payload": manifest_payload,
            "default_runtime_context_device": default_runtime_context_device,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if manifest_overrides_payload is not None:
            input_["manifest_overrides_payload"] = manifest_overrides_payload
        if application_instance_id_to_replace is not None:
            input_["application_instance_id_to_replace"] = (
                application_instance_id_to_replace
            )
        if runtime_role_arn is not None:
            input_["runtime_role_arn"] = runtime_role_arn
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_job_for_devices(
        self,
        *,
        device_ids: "capo_panorama.types.device_id_list.DeviceIdList",
        job_type: "capo_panorama.types.job_type.JobType",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        device_job_config: Optional[
            "capo_panorama.types.device_job_config.DeviceJobConfig"
        ] = None,
    ) -> "capo_panorama.types.create_job_for_devices_response.CreateJobForDevicesResponse":
        """<p>Creates a job to run on a device. A job can update a device's software or reboot it.</p>

        Args:
            device_ids (list[str]): <p>ID of target device.</p>
            device_job_config (capo_panorama.types.device_job_config.DeviceJobConfig, optional): <p>Configuration settings for a software update job.</p>
            job_type (str): <p>The type of job to run.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.create_job_for_devices_request.CreateJobForDevicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.create_job_for_devices_response.CreateJobForDevicesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.create_job_for_devices

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.create_job_for_devices.async_create_job_for_devices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateJobForDevices")
        )
        input_: capo_panorama.types.create_job_for_devices_request.CreateJobForDevicesRequest = {
            "device_ids": device_ids,
            "job_type": job_type,
        }
        if device_job_config is not None:
            input_["device_job_config"] = device_job_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_node_from_template_job(
        self,
        *,
        template_type: "capo_panorama.types.template_type.TemplateType",
        output_package_name: "capo_panorama.types.node_package_name.NodePackageName",
        output_package_version: "capo_panorama.types.node_package_version.NodePackageVersion",
        node_name: "capo_panorama.types.node_name.NodeName",
        template_parameters: "capo_panorama.types.template_parameters_map.TemplateParametersMap",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        node_description: Optional[
            "capo_panorama.types.description.Description"
        ] = None,
        job_tags: Optional["capo_panorama.types.job_tags_list.JobTagsList"] = None,
    ) -> "capo_panorama.types.create_node_from_template_job_response.CreateNodeFromTemplateJobResponse":
        """<p>Creates a camera stream node.</p>

        Args:
            template_type (str): <p>The type of node.</p>
            output_package_name (str): <p>An output package name for the node.</p>
            output_package_version (str): <p>An output package version for the node.</p>
            node_name (str): <p>A name for the node.</p>
            node_description (str, optional): <p>A description for the node.</p>
            template_parameters (dict[str, str]): <p>Template parameters for the node.</p>
            job_tags (list[capo_panorama.types.job_resource_tags.JobResourceTags], optional): <p>Tags for the job.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.create_node_from_template_job_request.CreateNodeFromTemplateJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.create_node_from_template_job_response.CreateNodeFromTemplateJobResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.create_node_from_template_job

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.create_node_from_template_job.async_create_node_from_template_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_panorama.types.create_node_from_template_job_request.CreateNodeFromTemplateJobRequest",
        ) -> dict[str, Any]:
            import capo_panorama.types.create_node_from_template_job_request

            return capo_panorama.types.create_node_from_template_job_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateNodeFromTemplateJob", redact_input=_redact_input),
        )
        input_: capo_panorama.types.create_node_from_template_job_request.CreateNodeFromTemplateJobRequest = {
            "template_type": template_type,
            "output_package_name": output_package_name,
            "output_package_version": output_package_version,
            "node_name": node_name,
            "template_parameters": template_parameters,
        }
        if node_description is not None:
            input_["node_description"] = node_description
        if job_tags is not None:
            input_["job_tags"] = job_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_package(
        self,
        *,
        package_name: "capo_panorama.types.node_package_name.NodePackageName",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        tags: Optional["capo_panorama.types.tag_map.TagMap"] = None,
    ) -> "capo_panorama.types.create_package_response.CreatePackageResponse":
        """<p>Creates a package and storage location in an Amazon S3 access point.</p>

        Args:
            package_name (str): <p>A name for the package.</p>
            tags (dict[str, str], optional): <p>Tags for the package.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.create_package_request.CreatePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.create_package_response.CreatePackageResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.create_package

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.create_package.async_create_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePackage")
        )
        input_: capo_panorama.types.create_package_request.CreatePackageRequest = {
            "package_name": package_name
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_package_import_job(
        self,
        *,
        job_type: "capo_panorama.types.package_import_job_type.PackageImportJobType",
        input_config: "capo_panorama.types.package_import_job_input_config.PackageImportJobInputConfig",
        output_config: "capo_panorama.types.package_import_job_output_config.PackageImportJobOutputConfig",
        client_token: "capo_panorama.types.client_token.ClientToken",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        job_tags: Optional["capo_panorama.types.job_tags_list.JobTagsList"] = None,
    ) -> "capo_panorama.types.create_package_import_job_response.CreatePackageImportJobResponse":
        """<p>Imports a node package.</p>

        Args:
            job_type (str): <p>A job type for the package import job.</p>
            input_config (capo_panorama.types.package_import_job_input_config.PackageImportJobInputConfig): <p>An input config for the package import job.</p>
            output_config (capo_panorama.types.package_import_job_output_config.PackageImportJobOutputConfig): <p>An output config for the package import job.</p>
            client_token (str): <p>A client token for the package import job.</p>
            job_tags (list[capo_panorama.types.job_resource_tags.JobResourceTags], optional): <p>Tags for the package import job.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.create_package_import_job_request.CreatePackageImportJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.create_package_import_job_response.CreatePackageImportJobResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.create_package_import_job

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.create_package_import_job.async_create_package_import_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePackageImportJob")
        )
        input_: capo_panorama.types.create_package_import_job_request.CreatePackageImportJobRequest = {
            "job_type": job_type,
            "input_config": input_config,
            "output_config": output_config,
            "client_token": client_token,
        }
        if job_tags is not None:
            input_["job_tags"] = job_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_device(
        self,
        *,
        device_id: "capo_panorama.types.device_id.DeviceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.delete_device_response.DeleteDeviceResponse":
        """<p>Deletes a device.</p>

        Args:
            device_id (str): <p>The device's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.delete_device_request.DeleteDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.delete_device_response.DeleteDeviceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.delete_device

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.delete_device.async_delete_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDevice")
        )
        input_: capo_panorama.types.delete_device_request.DeleteDeviceRequest = {
            "device_id": device_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_package(
        self,
        *,
        package_id: "capo_panorama.types.node_package_id.NodePackageId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        force_delete: Optional["capo_panorama.types.boolean.Boolean"] = None,
    ) -> "capo_panorama.types.delete_package_response.DeletePackageResponse":
        """<p>Deletes a package.</p> <note> <p>To delete a package, you need permission to call <code>s3:DeleteObject</code> in addition to permissions for the AWS Panorama API.</p> </note>

        Args:
            package_id (str): <p>The package's ID.</p>
            force_delete (bool, optional): <p>Delete the package even if it has artifacts stored in its access point. Deletes the package's artifacts from Amazon S3.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.delete_package_request.DeletePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.delete_package_response.DeletePackageResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.delete_package

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.delete_package.async_delete_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePackage")
        )
        input_: capo_panorama.types.delete_package_request.DeletePackageRequest = {
            "package_id": package_id
        }
        if force_delete is not None:
            input_["force_delete"] = force_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_package_version(
        self,
        *,
        package_id: "capo_panorama.types.node_package_id.NodePackageId",
        package_version: "capo_panorama.types.node_package_version.NodePackageVersion",
        patch_version: "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
        updated_latest_patch_version: Optional[
            "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion"
        ] = None,
    ) -> "capo_panorama.types.deregister_package_version_response.DeregisterPackageVersionResponse":
        """<p>Deregisters a package version.</p>

        Args:
            owner_account (str, optional): <p>An owner account.</p>
            package_id (str): <p>A package ID.</p>
            package_version (str): <p>A package version.</p>
            patch_version (str): <p>A patch version.</p>
            updated_latest_patch_version (str, optional): <p>If the version was marked latest, the new version to maker as latest.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.deregister_package_version_request.DeregisterPackageVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.deregister_package_version_response.DeregisterPackageVersionResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.deregister_package_version

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.deregister_package_version.async_deregister_package_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterPackageVersion")
        )
        input_: capo_panorama.types.deregister_package_version_request.DeregisterPackageVersionRequest = {
            "package_id": package_id,
            "package_version": package_version,
            "patch_version": patch_version,
        }
        if owner_account is not None:
            input_["owner_account"] = owner_account
        if updated_latest_patch_version is not None:
            input_["updated_latest_patch_version"] = updated_latest_patch_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_instance(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_application_instance_response.DescribeApplicationInstanceResponse":
        """<p>Returns information about an application instance on a device.</p>

        Args:
            application_instance_id (str): <p>The application instance's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_application_instance_request.DescribeApplicationInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_application_instance_response.DescribeApplicationInstanceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_application_instance

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_application_instance.async_describe_application_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationInstance")
        )
        input_: capo_panorama.types.describe_application_instance_request.DescribeApplicationInstanceRequest = {
            "application_instance_id": application_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_application_instance_details(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_application_instance_details_response.DescribeApplicationInstanceDetailsResponse":
        """<p>Returns information about an application instance's configuration manifest.</p>

        Args:
            application_instance_id (str): <p>The application instance's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_application_instance_details_request.DescribeApplicationInstanceDetailsRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_application_instance_details_response.DescribeApplicationInstanceDetailsResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_application_instance_details

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_application_instance_details.async_describe_application_instance_details(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationInstanceDetails")
        )
        input_: capo_panorama.types.describe_application_instance_details_request.DescribeApplicationInstanceDetailsRequest = {
            "application_instance_id": application_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_device(
        self,
        *,
        device_id: "capo_panorama.types.device_id.DeviceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_device_response.DescribeDeviceResponse":
        """<p>Returns information about a device.</p>

        Args:
            device_id (str): <p>The device's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_device_request.DescribeDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_device_response.DescribeDeviceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_device

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_device.async_describe_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDevice")
        )
        input_: capo_panorama.types.describe_device_request.DescribeDeviceRequest = {
            "device_id": device_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_device_job(
        self,
        *,
        job_id: "capo_panorama.types.job_id.JobId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_device_job_response.DescribeDeviceJobResponse":
        """<p>Returns information about a device job.</p>

        Args:
            job_id (str): <p>The job's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_device_job_request.DescribeDeviceJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_device_job_response.DescribeDeviceJobResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_device_job

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_device_job.async_describe_device_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeDeviceJob")
        )
        input_: capo_panorama.types.describe_device_job_request.DescribeDeviceJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_node(
        self,
        *,
        node_id: "capo_panorama.types.node_id.NodeId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
    ) -> "capo_panorama.types.describe_node_response.DescribeNodeResponse":
        """<p>Returns information about a node.</p>

        Args:
            node_id (str): <p>The node's ID.</p>
            owner_account (str, optional): <p>The account ID of the node's owner.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_node_request.DescribeNodeRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_node_response.DescribeNodeResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_node

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_node.async_describe_node(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeNode")
        )
        input_: capo_panorama.types.describe_node_request.DescribeNodeRequest = {
            "node_id": node_id
        }
        if owner_account is not None:
            input_["owner_account"] = owner_account

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_node_from_template_job(
        self,
        *,
        job_id: "capo_panorama.types.job_id.JobId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_node_from_template_job_response.DescribeNodeFromTemplateJobResponse":
        """<p>Returns information about a job to create a camera stream node.</p>

        Args:
            job_id (str): <p>The job's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_node_from_template_job_request.DescribeNodeFromTemplateJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_node_from_template_job_response.DescribeNodeFromTemplateJobResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_node_from_template_job

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_node_from_template_job.async_describe_node_from_template_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_panorama.types.describe_node_from_template_job_response.DescribeNodeFromTemplateJobResponse",
        ) -> dict[str, Any]:
            import capo_panorama.types.describe_node_from_template_job_response

            return capo_panorama.types.describe_node_from_template_job_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeNodeFromTemplateJob", redact_output=_redact_output
            ),
        )
        input_: capo_panorama.types.describe_node_from_template_job_request.DescribeNodeFromTemplateJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_package(
        self,
        *,
        package_id: "capo_panorama.types.node_package_id.NodePackageId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_package_response.DescribePackageResponse":
        """<p>Returns information about a package.</p>

        Args:
            package_id (str): <p>The package's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_package_request.DescribePackageRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_package_response.DescribePackageResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_package

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_package.async_describe_package(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePackage")
        )
        input_: capo_panorama.types.describe_package_request.DescribePackageRequest = {
            "package_id": package_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_package_import_job(
        self,
        *,
        job_id: "capo_panorama.types.job_id.JobId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.describe_package_import_job_response.DescribePackageImportJobResponse":
        """<p>Returns information about a package import job.</p>

        Args:
            job_id (str): <p>The job's ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_package_import_job_request.DescribePackageImportJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_package_import_job_response.DescribePackageImportJobResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_package_import_job

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_package_import_job.async_describe_package_import_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePackageImportJob")
        )
        input_: capo_panorama.types.describe_package_import_job_request.DescribePackageImportJobRequest = {
            "job_id": job_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_package_version(
        self,
        *,
        package_id: "capo_panorama.types.node_package_id.NodePackageId",
        package_version: "capo_panorama.types.node_package_version.NodePackageVersion",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
        patch_version: Optional[
            "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion"
        ] = None,
    ) -> "capo_panorama.types.describe_package_version_response.DescribePackageVersionResponse":
        """<p>Returns information about a package version.</p>

        Args:
            owner_account (str, optional): <p>The version's owner account.</p>
            package_id (str): <p>The version's ID.</p>
            package_version (str): <p>The version's version.</p>
            patch_version (str, optional): <p>The version's patch version.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.describe_package_version_request.DescribePackageVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.describe_package_version_response.DescribePackageVersionResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.describe_package_version

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.describe_package_version.async_describe_package_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePackageVersion")
        )
        input_: capo_panorama.types.describe_package_version_request.DescribePackageVersionRequest = {
            "package_id": package_id,
            "package_version": package_version,
        }
        if owner_account is not None:
            input_["owner_account"] = owner_account
        if patch_version is not None:
            input_["patch_version"] = patch_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_application_instance_dependencies(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "capo_panorama.types.list_application_instance_dependencies_response.ListApplicationInstanceDependenciesResponse":
        """<p>Returns a list of application instance dependencies.</p>

        Args:
            application_instance_id (str): <p>The application instance's ID.</p>
            max_results (int, optional): <p>The maximum number of application instance dependencies to return in one page of results.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_application_instance_dependencies_request.ListApplicationInstanceDependenciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_application_instance_dependencies_response.ListApplicationInstanceDependenciesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_application_instance_dependencies

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_application_instance_dependencies.async_list_application_instance_dependencies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationInstanceDependencies")
        )
        input_: capo_panorama.types.list_application_instance_dependencies_request.ListApplicationInstanceDependenciesRequest = {
            "application_instance_id": application_instance_id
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

    async def iter_list_application_instance_dependencies(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_application_instance_dependencies_response.ListApplicationInstanceDependenciesResponse]":
        _token = next_token
        while True:
            _response = await self.list_application_instance_dependencies(
                config_overrides=config_overrides,
                application_instance_id=application_instance_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_application_instance_node_instances(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "capo_panorama.types.list_application_instance_node_instances_response.ListApplicationInstanceNodeInstancesResponse":
        """<p>Returns a list of application node instances.</p>

        Args:
            application_instance_id (str): <p>The node instances' application instance ID.</p>
            max_results (int, optional): <p>The maximum number of node instances to return in one page of results.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_application_instance_node_instances_request.ListApplicationInstanceNodeInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_application_instance_node_instances_response.ListApplicationInstanceNodeInstancesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_application_instance_node_instances

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_application_instance_node_instances.async_list_application_instance_node_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationInstanceNodeInstances")
        )
        input_: capo_panorama.types.list_application_instance_node_instances_request.ListApplicationInstanceNodeInstancesRequest = {
            "application_instance_id": application_instance_id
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

    async def iter_list_application_instance_node_instances(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_application_instance_node_instances_response.ListApplicationInstanceNodeInstancesResponse]":
        _token = next_token
        while True:
            _response = await self.list_application_instance_node_instances(
                config_overrides=config_overrides,
                application_instance_id=application_instance_id,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_application_instances(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        device_id: Optional["capo_panorama.types.device_id.DeviceId"] = None,
        status_filter: Optional[
            "capo_panorama.types.status_filter.StatusFilter"
        ] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "capo_panorama.types.list_application_instances_response.ListApplicationInstancesResponse":
        """<p>Returns a list of application instances.</p>

        Args:
            device_id (str, optional): <p>The application instances' device ID.</p>
            status_filter (str, optional): <p>Only include instances with a specific status.</p>
            max_results (int, optional): <p>The maximum number of application instances to return in one page of results.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_application_instances_request.ListApplicationInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_application_instances_response.ListApplicationInstancesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_application_instances

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_application_instances.async_list_application_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApplicationInstances")
        )
        input_: capo_panorama.types.list_application_instances_request.ListApplicationInstancesRequest = {}
        if device_id is not None:
            input_["device_id"] = device_id
        if status_filter is not None:
            input_["status_filter"] = status_filter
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

    async def iter_list_application_instances(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        device_id: Optional["capo_panorama.types.device_id.DeviceId"] = None,
        status_filter: Optional[
            "capo_panorama.types.status_filter.StatusFilter"
        ] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_application_instances_response.ListApplicationInstancesResponse]":
        _token = next_token
        while True:
            _response = await self.list_application_instances(
                config_overrides=config_overrides,
                device_id=device_id,
                status_filter=status_filter,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_devices(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        sort_by: Optional[
            "capo_panorama.types.list_devices_sort_by.ListDevicesSortBy"
        ] = None,
        sort_order: Optional["capo_panorama.types.sort_order.SortOrder"] = None,
        name_filter: Optional["capo_panorama.types.name_filter.NameFilter"] = None,
        device_aggregated_status_filter: Optional[
            "capo_panorama.types.device_aggregated_status.DeviceAggregatedStatus"
        ] = None,
    ) -> "capo_panorama.types.list_devices_response.ListDevicesResponse":
        """<p>Returns a list of devices.</p>

        Args:
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of devices to return in one page of results.</p>
            sort_by (str, optional): <p>The target column to be sorted on. Default column sort is CREATED_TIME.</p>
            sort_order (str, optional): <p>The sorting order for the returned list. SortOrder is DESCENDING by default based on CREATED_TIME. Otherwise, SortOrder is ASCENDING.</p>
            name_filter (str, optional): <p>Filter based on device's name. Prefixes supported.</p>
            device_aggregated_status_filter (str, optional): <p>Filter based on a device's status.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_devices_request.ListDevicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_devices_response.ListDevicesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_devices

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_devices.async_list_devices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDevices")
        )
        input_: capo_panorama.types.list_devices_request.ListDevicesRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if name_filter is not None:
            input_["name_filter"] = name_filter
        if device_aggregated_status_filter is not None:
            input_["device_aggregated_status_filter"] = device_aggregated_status_filter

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
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        sort_by: Optional[
            "capo_panorama.types.list_devices_sort_by.ListDevicesSortBy"
        ] = None,
        sort_order: Optional["capo_panorama.types.sort_order.SortOrder"] = None,
        name_filter: Optional["capo_panorama.types.name_filter.NameFilter"] = None,
        device_aggregated_status_filter: Optional[
            "capo_panorama.types.device_aggregated_status.DeviceAggregatedStatus"
        ] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_devices_response.ListDevicesResponse]":
        _token = next_token
        while True:
            _response = await self.list_devices(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
                sort_by=sort_by,
                sort_order=sort_order,
                name_filter=name_filter,
                device_aggregated_status_filter=device_aggregated_status_filter,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_devices_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        device_id: Optional["capo_panorama.types.device_id.DeviceId"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "capo_panorama.types.list_devices_jobs_response.ListDevicesJobsResponse":
        """<p>Returns a list of jobs.</p>

        Args:
            device_id (str, optional): <p>Filter results by the job's target device ID.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of device jobs to return in one page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_devices_jobs_request.ListDevicesJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_devices_jobs_response.ListDevicesJobsResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_devices_jobs

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_devices_jobs.async_list_devices_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDevicesJobs")
        )
        input_: capo_panorama.types.list_devices_jobs_request.ListDevicesJobsRequest = {}
        if device_id is not None:
            input_["device_id"] = device_id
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

    async def iter_list_devices_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        device_id: Optional["capo_panorama.types.device_id.DeviceId"] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_devices_jobs_response.ListDevicesJobsResponse]":
        _token = next_token
        while True:
            _response = await self.list_devices_jobs(
                config_overrides=config_overrides,
                device_id=device_id,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_node_from_template_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "capo_panorama.types.list_node_from_template_jobs_response.ListNodeFromTemplateJobsResponse":
        """<p>Returns a list of camera stream node jobs.</p>

        Args:
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of node from template jobs to return in one page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_node_from_template_jobs_request.ListNodeFromTemplateJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_node_from_template_jobs_response.ListNodeFromTemplateJobsResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_node_from_template_jobs

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_node_from_template_jobs.async_list_node_from_template_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNodeFromTemplateJobs")
        )
        input_: capo_panorama.types.list_node_from_template_jobs_request.ListNodeFromTemplateJobsRequest = {}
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

    async def iter_list_node_from_template_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_node_from_template_jobs_response.ListNodeFromTemplateJobsResponse]":
        _token = next_token
        while True:
            _response = await self.list_node_from_template_jobs(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_nodes(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        category: Optional["capo_panorama.types.node_category.NodeCategory"] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
        package_name: Optional[
            "capo_panorama.types.node_package_name.NodePackageName"
        ] = None,
        package_version: Optional[
            "capo_panorama.types.node_package_version.NodePackageVersion"
        ] = None,
        patch_version: Optional[
            "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion"
        ] = None,
        next_token: Optional["capo_panorama.types.token.Token"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "capo_panorama.types.list_nodes_response.ListNodesResponse":
        """<p>Returns a list of nodes.</p>

        Args:
            category (str, optional): <p>Search for nodes by category.</p>
            owner_account (str, optional): <p>Search for nodes by the account ID of the nodes' owner.</p>
            package_name (str, optional): <p>Search for nodes by name.</p>
            package_version (str, optional): <p>Search for nodes by version.</p>
            patch_version (str, optional): <p>Search for nodes by patch version.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of nodes to return in one page of results.</p>

        Raises:
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_nodes_request.ListNodesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_nodes_response.ListNodesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_nodes

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_nodes.async_list_nodes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNodes")
        )
        input_: capo_panorama.types.list_nodes_request.ListNodesRequest = {}
        if category is not None:
            input_["category"] = category
        if owner_account is not None:
            input_["owner_account"] = owner_account
        if package_name is not None:
            input_["package_name"] = package_name
        if package_version is not None:
            input_["package_version"] = package_version
        if patch_version is not None:
            input_["patch_version"] = patch_version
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

    async def iter_list_nodes(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        category: Optional["capo_panorama.types.node_category.NodeCategory"] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
        package_name: Optional[
            "capo_panorama.types.node_package_name.NodePackageName"
        ] = None,
        package_version: Optional[
            "capo_panorama.types.node_package_version.NodePackageVersion"
        ] = None,
        patch_version: Optional[
            "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion"
        ] = None,
        next_token: Optional["capo_panorama.types.token.Token"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_nodes_response.ListNodesResponse]":
        _token = next_token
        while True:
            _response = await self.list_nodes(
                config_overrides=config_overrides,
                category=category,
                owner_account=owner_account,
                package_name=package_name,
                package_version=package_version,
                patch_version=patch_version,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_package_import_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "capo_panorama.types.list_package_import_jobs_response.ListPackageImportJobsResponse":
        """<p>Returns a list of package import jobs.</p>

        Args:
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of package import jobs to return in one page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_package_import_jobs_request.ListPackageImportJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_package_import_jobs_response.ListPackageImportJobsResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_package_import_jobs

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_package_import_jobs.async_list_package_import_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPackageImportJobs")
        )
        input_: capo_panorama.types.list_package_import_jobs_request.ListPackageImportJobsRequest = {}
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

    async def iter_list_package_import_jobs(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        next_token: Optional["capo_panorama.types.next_token.NextToken"] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
    ) -> "AsyncIterator[capo_panorama.types.list_package_import_jobs_response.ListPackageImportJobsResponse]":
        _token = next_token
        while True:
            _response = await self.list_package_import_jobs(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_packages(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.token.Token"] = None,
    ) -> "capo_panorama.types.list_packages_response.ListPackagesResponse":
        """<p>Returns a list of packages.</p>

        Args:
            max_results (int, optional): <p>The maximum number of packages to return in one page of results.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_packages_request.ListPackagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_packages_response.ListPackagesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_packages

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_packages.async_list_packages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPackages")
        )
        input_: capo_panorama.types.list_packages_request.ListPackagesRequest = {}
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

    async def iter_list_packages(
        self,
        *,
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        max_results: Optional["capo_panorama.types.max_size25.MaxSize25"] = None,
        next_token: Optional["capo_panorama.types.token.Token"] = None,
    ) -> (
        "AsyncIterator[capo_panorama.types.list_packages_response.ListPackagesResponse]"
    ):
        _token = next_token
        while True:
            _response = await self.list_packages(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_panorama.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns a list of tags for a resource.</p>

        Args:
            resource_arn (str): <p>The resource's ARN.</p>

        Raises:
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_panorama.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def provision_device(
        self,
        *,
        name: "capo_panorama.types.device_name.DeviceName",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        description: Optional["capo_panorama.types.description.Description"] = None,
        tags: Optional["capo_panorama.types.tag_map.TagMap"] = None,
        networking_configuration: Optional[
            "capo_panorama.types.network_payload.NetworkPayload"
        ] = None,
    ) -> "capo_panorama.types.provision_device_response.ProvisionDeviceResponse":
        """<p>Creates a device and returns a configuration archive. The configuration archive is a ZIP file that contains a provisioning certificate that is valid for 5 minutes. Name the configuration archive <code>certificates-omni_<i>device-name</i>.zip</code> and transfer it to the device within 5 minutes. Use the included USB storage device and connect it to the USB 3.0 port next to the HDMI output.</p>

        Args:
            name (str): <p>A name for the device.</p>
            description (str, optional): <p>A description for the device.</p>
            tags (dict[str, str], optional): <p>Tags for the device.</p>
            networking_configuration (capo_panorama.types.network_payload.NetworkPayload, optional): <p>A networking configuration for the device.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a limit to be exceeded.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.provision_device_request.ProvisionDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.provision_device_response.ProvisionDeviceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.provision_device

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.provision_device.async_provision_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ProvisionDevice")
        )
        input_: capo_panorama.types.provision_device_request.ProvisionDeviceRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if networking_configuration is not None:
            input_["networking_configuration"] = networking_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_package_version(
        self,
        *,
        package_id: "capo_panorama.types.node_package_id.NodePackageId",
        package_version: "capo_panorama.types.node_package_version.NodePackageVersion",
        patch_version: "capo_panorama.types.node_package_patch_version.NodePackagePatchVersion",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        owner_account: Optional[
            "capo_panorama.types.package_owner_account.PackageOwnerAccount"
        ] = None,
        mark_latest: Optional[
            "capo_panorama.types.mark_latest_patch.MarkLatestPatch"
        ] = None,
    ) -> "capo_panorama.types.register_package_version_response.RegisterPackageVersionResponse":
        """<p>Registers a package version.</p>

        Args:
            owner_account (str, optional): <p>An owner account.</p>
            package_id (str): <p>A package ID.</p>
            package_version (str): <p>A package version.</p>
            patch_version (str): <p>A patch version.</p>
            mark_latest (bool, optional): <p>Whether to mark the new version as the latest version.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.register_package_version_request.RegisterPackageVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.register_package_version_response.RegisterPackageVersionResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.register_package_version

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.register_package_version.async_register_package_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterPackageVersion")
        )
        input_: capo_panorama.types.register_package_version_request.RegisterPackageVersionRequest = {
            "package_id": package_id,
            "package_version": package_version,
            "patch_version": patch_version,
        }
        if owner_account is not None:
            input_["owner_account"] = owner_account
        if mark_latest is not None:
            input_["mark_latest"] = mark_latest

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def remove_application_instance(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.remove_application_instance_response.RemoveApplicationInstanceResponse":
        """<p>Removes an application instance.</p>

        Args:
            application_instance_id (str): <p>An application instance ID.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.remove_application_instance_request.RemoveApplicationInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.remove_application_instance_response.RemoveApplicationInstanceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.remove_application_instance

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.remove_application_instance.async_remove_application_instance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RemoveApplicationInstance")
        )
        input_: capo_panorama.types.remove_application_instance_request.RemoveApplicationInstanceRequest = {
            "application_instance_id": application_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def signal_application_instance_node_instances(
        self,
        *,
        application_instance_id: "capo_panorama.types.application_instance_id.ApplicationInstanceId",
        node_signals: "capo_panorama.types.node_signal_list.NodeSignalList",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.signal_application_instance_node_instances_response.SignalApplicationInstanceNodeInstancesResponse":
        """<p>Signal camera nodes to stop or resume.</p>

        Args:
            application_instance_id (str): <p>An application instance ID.</p>
            node_signals (list[capo_panorama.types.node_signal.NodeSignal]): <p>A list of signals.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would cause a limit to be exceeded.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.signal_application_instance_node_instances_request.SignalApplicationInstanceNodeInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.signal_application_instance_node_instances_response.SignalApplicationInstanceNodeInstancesResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.signal_application_instance_node_instances

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.signal_application_instance_node_instances.async_signal_application_instance_node_instances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SignalApplicationInstanceNodeInstances")
        )
        input_: capo_panorama.types.signal_application_instance_node_instances_request.SignalApplicationInstanceNodeInstancesRequest = {
            "application_instance_id": application_instance_id,
            "node_signals": node_signals,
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
        resource_arn: "capo_panorama.types.resource_arn.ResourceArn",
        tags: "capo_panorama.types.tag_map.TagMap",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.tag_resource_response.TagResourceResponse":
        """<p>Tags a resource.</p>

        Args:
            resource_arn (str): <p>The resource's ARN.</p>
            tags (dict[str, str]): <p>Tags for the resource.</p>

        Raises:
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.tag_resource

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_panorama.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_panorama.types.resource_arn.ResourceArn",
        tag_keys: "capo_panorama.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
    ) -> "capo_panorama.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from a resource.</p>

        Args:
            resource_arn (str): <p>The resource's ARN.</p>
            tag_keys (list[str]): <p>Tag keys to remove.</p>

        Raises:
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.untag_resource

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_panorama.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_device_metadata(
        self,
        *,
        device_id: "capo_panorama.types.device_id.DeviceId",
        config_overrides: Optional[AsyncPanoramaClientConfig] = None,
        description: Optional["capo_panorama.types.description.Description"] = None,
    ) -> "capo_panorama.types.update_device_metadata_response.UpdateDeviceMetadataResponse":
        """<p>Updates a device's metadata.</p>

        Args:
            device_id (str): <p>The device's ID.</p>
            description (str, optional): <p>A description for the device.</p>

        Raises:
            capo_panorama.errors.access_denied_exception.AccessDeniedException: <p>The requestor does not have permission to access the target action or resource.</p>
            capo_panorama.errors.conflict_exception.ConflictException: <p>The target resource is in use.</p>
            capo_panorama.errors.internal_server_exception.InternalServerException: <p>An internal error occurred.</p>
            capo_panorama.errors.resource_not_found_exception.ResourceNotFoundException: <p>The target resource was not found.</p>
            capo_panorama.errors.validation_exception.ValidationException: <p>The request contains an invalid parameter value.</p>
            capo_panorama.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_panorama.types.update_device_metadata_request.UpdateDeviceMetadataRequest]",
        ) -> AsyncOperationResponse[
            "capo_panorama.types.update_device_metadata_response.UpdateDeviceMetadataResponse"
        ]:
            import capo_panorama._operations.omni_cloud_service_lambda.update_device_metadata

            (
                output,
                http_response,
            ) = await capo_panorama._operations.omni_cloud_service_lambda.update_device_metadata.async_update_device_metadata(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDeviceMetadata")
        )
        input_: capo_panorama.types.update_device_metadata_request.UpdateDeviceMetadataRequest = {
            "device_id": device_id
        }
        if description is not None:
            input_["description"] = description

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
