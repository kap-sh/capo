"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#EUCMIFrontendAPIService``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_workspaces_instances._auth._signers
import capo_workspaces_instances._auth._sigv4
from capo_workspaces_instances._auth._identity import Credentials
from capo_workspaces_instances._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_workspaces_instances._auth._zapros_handler import AuthMiddleware
from capo_workspaces_instances._pagination import resolve_path as _resolve_path
from capo_workspaces_instances._services._aws_config import aaws_config
from capo_workspaces_instances._services._pipeline import (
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
    import capo_workspaces_instances.types.associate_volume_request
    import capo_workspaces_instances.types.associate_volume_response
    import capo_workspaces_instances.types.billing_configuration
    import capo_workspaces_instances.types.client_token
    import capo_workspaces_instances.types.create_volume_request
    import capo_workspaces_instances.types.create_volume_response
    import capo_workspaces_instances.types.create_workspace_instance_request
    import capo_workspaces_instances.types.create_workspace_instance_response
    import capo_workspaces_instances.types.delete_volume_request
    import capo_workspaces_instances.types.delete_volume_response
    import capo_workspaces_instances.types.delete_workspace_instance_request
    import capo_workspaces_instances.types.delete_workspace_instance_response
    import capo_workspaces_instances.types.device_name
    import capo_workspaces_instances.types.disassociate_mode_enum
    import capo_workspaces_instances.types.disassociate_volume_request
    import capo_workspaces_instances.types.disassociate_volume_response
    import capo_workspaces_instances.types.get_workspace_instance_request
    import capo_workspaces_instances.types.get_workspace_instance_response
    import capo_workspaces_instances.types.instance_configuration_filter
    import capo_workspaces_instances.types.instance_type_info
    import capo_workspaces_instances.types.kms_key_id
    import capo_workspaces_instances.types.list_instance_types_max_results
    import capo_workspaces_instances.types.list_instance_types_request
    import capo_workspaces_instances.types.list_instance_types_response
    import capo_workspaces_instances.types.list_regions_request
    import capo_workspaces_instances.types.list_regions_response
    import capo_workspaces_instances.types.list_tags_for_resource_request
    import capo_workspaces_instances.types.list_tags_for_resource_response
    import capo_workspaces_instances.types.list_workspace_instances_request
    import capo_workspaces_instances.types.list_workspace_instances_response
    import capo_workspaces_instances.types.managed_instance_request
    import capo_workspaces_instances.types.max_results
    import capo_workspaces_instances.types.modify_volume_request
    import capo_workspaces_instances.types.modify_volume_response
    import capo_workspaces_instances.types.next_token
    import capo_workspaces_instances.types.non_negative_integer
    import capo_workspaces_instances.types.provision_states
    import capo_workspaces_instances.types.region
    import capo_workspaces_instances.types.snapshot_id
    import capo_workspaces_instances.types.string64
    import capo_workspaces_instances.types.tag_key_list
    import capo_workspaces_instances.types.tag_list
    import capo_workspaces_instances.types.tag_resource_request
    import capo_workspaces_instances.types.tag_resource_response
    import capo_workspaces_instances.types.tag_specifications
    import capo_workspaces_instances.types.untag_resource_request
    import capo_workspaces_instances.types.untag_resource_response
    import capo_workspaces_instances.types.volume_id
    import capo_workspaces_instances.types.volume_size_in_gb
    import capo_workspaces_instances.types.volume_type_enum
    import capo_workspaces_instances.types.workspace_instance
    import capo_workspaces_instances.types.workspace_instance_id


class AsyncWorkspacesInstancesClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_0", "rpcv2Cbor"]
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncWorkspacesInstancesClient:
    """A client for the ``WorkspacesInstances`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        protocol: Literal["awsJson1_0", "rpcv2Cbor"] = "awsJson1_0",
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
        self._config = AsyncWorkspacesInstancesClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def _operation_options(
        self,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncWorkspacesInstancesClientConfig = config_overrides or {}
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
            protocol=overrides.get(
                "protocol", self._config.get("protocol", "awsJson1_0")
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

    async def associate_volume(
        self,
        *,
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        volume_id: "capo_workspaces_instances.types.volume_id.VolumeId",
        device: "capo_workspaces_instances.types.device_name.DeviceName",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.associate_volume_response.AssociateVolumeResponse":
        """<p>Attaches a volume to a WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>WorkSpace Instance to attach volume to.</p>
            volume_id (str): <p>Volume to be attached.</p>
            device (str): <p>Device path for volume attachment.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.associate_volume_request.AssociateVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.associate_volume_response.AssociateVolumeResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.associate_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.associate_volume.async_associate_volume(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.associate_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.associate_volume.async_associate_volume(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateVolume")
        )
        input_: capo_workspaces_instances.types.associate_volume_request.AssociateVolumeRequest = {
            "workspace_instance_id": workspace_instance_id,
            "volume_id": volume_id,
            "device": device,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_volume(
        self,
        *,
        availability_zone: "capo_workspaces_instances.types.string64.String64",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces_instances.types.client_token.ClientToken"
        ] = None,
        encrypted: Optional[bool] = None,
        iops: Optional[
            "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
        ] = None,
        kms_key_id: Optional[
            "capo_workspaces_instances.types.kms_key_id.KmsKeyId"
        ] = None,
        size_in_gb: Optional[
            "capo_workspaces_instances.types.volume_size_in_gb.VolumeSizeInGB"
        ] = None,
        snapshot_id: Optional[
            "capo_workspaces_instances.types.snapshot_id.SnapshotId"
        ] = None,
        tag_specifications: Optional[
            "capo_workspaces_instances.types.tag_specifications.TagSpecifications"
        ] = None,
        throughput: Optional[
            "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
        ] = None,
        volume_type: Optional[
            "capo_workspaces_instances.types.volume_type_enum.VolumeTypeEnum"
        ] = None,
    ) -> "capo_workspaces_instances.types.create_volume_response.CreateVolumeResponse":
        """<p>Creates a new volume for WorkSpace Instances.</p>

        Args:
            availability_zone (str): <p>Availability zone for the volume.</p>
            client_token (str, optional): <p>Unique token to prevent duplicate volume creation.</p>
            encrypted (bool, optional): <p>Indicates if the volume should be encrypted.</p>
            iops (int, optional): <p>Input/output operations per second for the volume.</p>
            kms_key_id (str, optional): <p>KMS key for volume encryption.</p>
            size_in_gb (int, optional): <p>Volume size in gigabytes.</p>
            snapshot_id (str, optional): <p>Source snapshot for volume creation.</p>
            tag_specifications (list[capo_workspaces_instances.types.tag_specification.TagSpecification], optional): <p>Metadata tags for the volume.</p>
            throughput (int, optional): <p>Volume throughput performance.</p>
            volume_type (capo_workspaces_instances.types.volume_type_enum.VolumeTypeEnum, optional): <p>Type of EBS volume.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Indicates that a service quota has been exceeded.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.create_volume_request.CreateVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.create_volume_response.CreateVolumeResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.create_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.create_volume.async_create_volume(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.create_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.create_volume.async_create_volume(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.create_volume_request.CreateVolumeRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.create_volume_request

            return (
                capo_workspaces_instances.types.create_volume_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateVolume", redact_input=_redact_input),
        )
        input_: capo_workspaces_instances.types.create_volume_request.CreateVolumeRequest = {
            "availability_zone": availability_zone
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if encrypted is not None:
            input_["encrypted"] = encrypted
        if iops is not None:
            input_["iops"] = iops
        if kms_key_id is not None:
            input_["kms_key_id"] = kms_key_id
        if size_in_gb is not None:
            input_["size_in_gb"] = size_in_gb
        if snapshot_id is not None:
            input_["snapshot_id"] = snapshot_id
        if tag_specifications is not None:
            input_["tag_specifications"] = tag_specifications
        if throughput is not None:
            input_["throughput"] = throughput
        if volume_type is not None:
            input_["volume_type"] = volume_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_workspace_instance(
        self,
        *,
        managed_instance: "capo_workspaces_instances.types.managed_instance_request.ManagedInstanceRequest",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        client_token: Optional[
            "capo_workspaces_instances.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_workspaces_instances.types.tag_list.TagList"] = None,
        billing_configuration: Optional[
            "capo_workspaces_instances.types.billing_configuration.BillingConfiguration"
        ] = None,
    ) -> "capo_workspaces_instances.types.create_workspace_instance_response.CreateWorkspaceInstanceResponse":
        """<p>Launches a new WorkSpace Instance with specified configuration parameters, enabling programmatic workspace deployment.</p>

        Args:
            client_token (str, optional): <p>Unique token to ensure idempotent instance creation, preventing duplicate workspace launches.</p>
            tags (list[capo_workspaces_instances.types.tag.Tag], optional): <p>Optional metadata tags for categorizing and managing WorkSpaces Instances.</p>
            managed_instance (capo_workspaces_instances.types.managed_instance_request.ManagedInstanceRequest): <p>Comprehensive configuration settings for the WorkSpaces Instance, including network, compute, and storage parameters.</p>
            billing_configuration (capo_workspaces_instances.types.billing_configuration.BillingConfiguration, optional): <p>Optional billing configuration for the WorkSpace Instance. Allows customers to specify their preferred billing mode when creating a new instance. Defaults to hourly billing if not specified.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Indicates that a service quota has been exceeded.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.create_workspace_instance_request.CreateWorkspaceInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.create_workspace_instance_response.CreateWorkspaceInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.create_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.create_workspace_instance.async_create_workspace_instance(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.create_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.create_workspace_instance.async_create_workspace_instance(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.create_workspace_instance_request.CreateWorkspaceInstanceRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.create_workspace_instance_request

            return capo_workspaces_instances.types.create_workspace_instance_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateWorkspaceInstance", redact_input=_redact_input),
        )
        input_: capo_workspaces_instances.types.create_workspace_instance_request.CreateWorkspaceInstanceRequest = {
            "managed_instance": managed_instance
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags
        if billing_configuration is not None:
            input_["billing_configuration"] = billing_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_volume(
        self,
        *,
        volume_id: "capo_workspaces_instances.types.volume_id.VolumeId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.delete_volume_response.DeleteVolumeResponse":
        """<p>Deletes a specified volume.</p>

        Args:
            volume_id (str): <p>Identifier of the volume to delete.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.delete_volume_request.DeleteVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.delete_volume_response.DeleteVolumeResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.delete_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.delete_volume.async_delete_volume(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.delete_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.delete_volume.async_delete_volume(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVolume")
        )
        input_: capo_workspaces_instances.types.delete_volume_request.DeleteVolumeRequest = {
            "volume_id": volume_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_workspace_instance(
        self,
        *,
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.delete_workspace_instance_response.DeleteWorkspaceInstanceResponse":
        """<p>Deletes the specified WorkSpace</p> <important> <p>Usage of this API will result in deletion of the resource in question.</p> </important>

        Args:
            workspace_instance_id (str): <p>Unique identifier of the WorkSpaces Instance targeted for deletion.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.delete_workspace_instance_request.DeleteWorkspaceInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.delete_workspace_instance_response.DeleteWorkspaceInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.delete_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.delete_workspace_instance.async_delete_workspace_instance(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.delete_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.delete_workspace_instance.async_delete_workspace_instance(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteWorkspaceInstance")
        )
        input_: capo_workspaces_instances.types.delete_workspace_instance_request.DeleteWorkspaceInstanceRequest = {
            "workspace_instance_id": workspace_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_volume(
        self,
        *,
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        volume_id: "capo_workspaces_instances.types.volume_id.VolumeId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        device: Optional[
            "capo_workspaces_instances.types.device_name.DeviceName"
        ] = None,
        disassociate_mode: Optional[
            "capo_workspaces_instances.types.disassociate_mode_enum.DisassociateModeEnum"
        ] = None,
    ) -> "capo_workspaces_instances.types.disassociate_volume_response.DisassociateVolumeResponse":
        """<p>Detaches a volume from a WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>WorkSpace Instance to detach volume from.</p>
            volume_id (str): <p>Volume to be detached.</p>
            device (str, optional): <p>Device path of volume to detach.</p>
            disassociate_mode (capo_workspaces_instances.types.disassociate_mode_enum.DisassociateModeEnum, optional): <p>Mode for volume detachment.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.disassociate_volume_request.DisassociateVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.disassociate_volume_response.DisassociateVolumeResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.disassociate_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.disassociate_volume.async_disassociate_volume(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.disassociate_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.disassociate_volume.async_disassociate_volume(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateVolume")
        )
        input_: capo_workspaces_instances.types.disassociate_volume_request.DisassociateVolumeRequest = {
            "workspace_instance_id": workspace_instance_id,
            "volume_id": volume_id,
        }
        if device is not None:
            input_["device"] = device
        if disassociate_mode is not None:
            input_["disassociate_mode"] = disassociate_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_workspace_instance(
        self,
        *,
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.get_workspace_instance_response.GetWorkspaceInstanceResponse":
        """<p>Retrieves detailed information about a specific WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>Unique identifier of the WorkSpace Instance to retrieve.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.get_workspace_instance_request.GetWorkspaceInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.get_workspace_instance_response.GetWorkspaceInstanceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.get_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.get_workspace_instance.async_get_workspace_instance(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.get_workspace_instance

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.get_workspace_instance.async_get_workspace_instance(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetWorkspaceInstance")
        )
        input_: capo_workspaces_instances.types.get_workspace_instance_request.GetWorkspaceInstanceRequest = {
            "workspace_instance_id": workspace_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_instance_types(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.list_instance_types_max_results.ListInstanceTypesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
        instance_configuration_filter: Optional[
            "capo_workspaces_instances.types.instance_configuration_filter.InstanceConfigurationFilter"
        ] = None,
    ) -> "capo_workspaces_instances.types.list_instance_types_response.ListInstanceTypesResponse":
        """<p>Retrieves a list of instance types supported by Amazon WorkSpaces Instances, enabling precise workspace infrastructure configuration.</p>

        Args:
            max_results (int, optional): <p>Maximum number of instance types to return in a single API call. Enables pagination of instance type results.</p>
            next_token (str, optional): <p>Pagination token for retrieving subsequent pages of instance type results.</p>
            instance_configuration_filter (capo_workspaces_instances.types.instance_configuration_filter.InstanceConfigurationFilter, optional): <p>Optional filter to narrow instance type results based on configuration requirements. Only returns instance types that support the specified combination of tenancy, platform type, and billing mode.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.list_instance_types_request.ListInstanceTypesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.list_instance_types_response.ListInstanceTypesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_instance_types

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_instance_types.async_list_instance_types(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_instance_types

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_instance_types.async_list_instance_types(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.list_instance_types_request.ListInstanceTypesRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_instance_types_request

            return capo_workspaces_instances.types.list_instance_types_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_workspaces_instances.types.list_instance_types_response.ListInstanceTypesResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_instance_types_response

            return capo_workspaces_instances.types.list_instance_types_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListInstanceTypes",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_workspaces_instances.types.list_instance_types_request.ListInstanceTypesRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if instance_configuration_filter is not None:
            input_["instance_configuration_filter"] = instance_configuration_filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_instance_types(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.list_instance_types_max_results.ListInstanceTypesMaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
        instance_configuration_filter: Optional[
            "capo_workspaces_instances.types.instance_configuration_filter.InstanceConfigurationFilter"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces_instances.types.instance_type_info.InstanceTypeInfo]":
        _token = next_token
        while True:
            _response = await self.list_instance_types(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                instance_configuration_filter=instance_configuration_filter,
            )
            _page = _resolve_path(_response, ("instance_types",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_regions(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
    ) -> "capo_workspaces_instances.types.list_regions_response.ListRegionsResponse":
        """<p>Retrieves a list of AWS regions supported by Amazon WorkSpaces Instances, enabling region discovery for workspace deployments.</p>

        Args:
            max_results (int, optional): <p>Maximum number of regions to return in a single API call. Enables pagination of region results.</p>
            next_token (str, optional): <p>Pagination token for retrieving subsequent pages of region results.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.list_regions_request.ListRegionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.list_regions_response.ListRegionsResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_regions

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_regions.async_list_regions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_regions

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_regions.async_list_regions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.list_regions_request.ListRegionsRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_regions_request

            return (
                capo_workspaces_instances.types.list_regions_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_workspaces_instances.types.list_regions_response.ListRegionsResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_regions_response

            return (
                capo_workspaces_instances.types.list_regions_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListRegions", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_workspaces_instances.types.list_regions_request.ListRegionsRequest = {}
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

    async def iter_list_regions(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces_instances.types.region.Region]":
        _token = next_token
        while True:
            _response = await self.list_regions(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("regions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Retrieves tags for a WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>Unique identifier of the WorkSpace Instance.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_workspaces_instances.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "workspace_instance_id": workspace_instance_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_workspace_instances(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        provision_states: Optional[
            "capo_workspaces_instances.types.provision_states.ProvisionStates"
        ] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
    ) -> "capo_workspaces_instances.types.list_workspace_instances_response.ListWorkspaceInstancesResponse":
        """<p>Retrieves a collection of WorkSpaces Instances based on specified filters.</p>

        Args:
            provision_states (list[capo_workspaces_instances.types.provision_state_enum.ProvisionStateEnum], optional): <p>Filter WorkSpaces Instances by their current provisioning states.</p>
            max_results (int, optional): <p>Maximum number of WorkSpaces Instances to return in a single response.</p>
            next_token (str, optional): <p>Pagination token for retrieving subsequent pages of WorkSpaces Instances.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.list_workspace_instances_request.ListWorkspaceInstancesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.list_workspace_instances_response.ListWorkspaceInstancesResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_workspace_instances

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.list_workspace_instances.async_list_workspace_instances(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_workspace_instances

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.list_workspace_instances.async_list_workspace_instances(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.list_workspace_instances_request.ListWorkspaceInstancesRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_workspace_instances_request

            return capo_workspaces_instances.types.list_workspace_instances_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_workspaces_instances.types.list_workspace_instances_response.ListWorkspaceInstancesResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.list_workspace_instances_response

            return capo_workspaces_instances.types.list_workspace_instances_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListWorkspaceInstances",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_workspaces_instances.types.list_workspace_instances_request.ListWorkspaceInstancesRequest = {}
        if provision_states is not None:
            input_["provision_states"] = provision_states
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

    async def iter_list_workspace_instances(
        self,
        *,
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        provision_states: Optional[
            "capo_workspaces_instances.types.provision_states.ProvisionStates"
        ] = None,
        max_results: Optional[
            "capo_workspaces_instances.types.max_results.MaxResults"
        ] = None,
        next_token: Optional[
            "capo_workspaces_instances.types.next_token.NextToken"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces_instances.types.workspace_instance.WorkspaceInstance]":
        _token = next_token
        while True:
            _response = await self.list_workspace_instances(
                config_overrides=config_overrides,
                provision_states=provision_states,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("workspace_instances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def modify_volume(
        self,
        *,
        volume_id: "capo_workspaces_instances.types.volume_id.VolumeId",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
        size_in_gb: Optional[
            "capo_workspaces_instances.types.volume_size_in_gb.VolumeSizeInGB"
        ] = None,
        volume_type: Optional[
            "capo_workspaces_instances.types.volume_type_enum.VolumeTypeEnum"
        ] = None,
        iops: Optional[
            "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
        ] = None,
        throughput: Optional[
            "capo_workspaces_instances.types.non_negative_integer.NonNegativeInteger"
        ] = None,
        client_token: Optional[
            "capo_workspaces_instances.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_workspaces_instances.types.modify_volume_response.ModifyVolumeResponse":
        """<p>Modifies the size, volume type, IOPS (input/output operations per second), or throughput of a volume. When you modify a volume, you must specify at least one of these parameters. You can modify a volume only after any previous modification for that volume has finished.</p> <p>To track the progress of a modification, use the Amazon EC2 <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVolumesModifications.html">DescribeVolumesModifications</a> operation. For more information, see <a href="https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-modifications.html">Monitor the progress of Amazon EBS volume modifications</a> in the <i>Amazon EBS User Guide</i>.</p> <p>After you increase the size of a volume, you must extend the partition and file system to use the new storage capacity. For more information, see <a href="https://docs.aws.amazon.com/ebs/latest/userguide/recognize-expanded-volume-linux.html">Extend the file system after resizing an Amazon EBS volume</a> in the <i>Amazon EBS User Guide</i>, which covers both <a href="https://docs.aws.amazon.com/ebs/latest/userguide/recognize-expanded-volume-linux.html#extend-linux">Linux</a> and <a href="https://docs.aws.amazon.com/ebs/latest/userguide/recognize-expanded-volume-linux.html#extend-windows">Windows</a> instances.</p>

        Args:
            volume_id (str): <p>Specifies the identifier of the volume to modify.</p>
            size_in_gb (int, optional): <p>Specifies the target size of the volume, in GiB. The target size must be greater than or equal to the current size of the volume. If you don't specify a size, the current size is retained.</p>
            volume_type (capo_workspaces_instances.types.volume_type_enum.VolumeTypeEnum, optional): <p>Specifies the target Amazon Elastic Block Store (Amazon EBS) volume type. If you don't specify a volume type, the current volume type is retained.</p>
            iops (int, optional): <p>Specifies the target IOPS rate of the volume. This parameter is valid only for <code>gp3</code>, <code>io1</code>, and <code>io2</code> volumes. If you don't specify IOPS and keep the same volume type, the current IOPS rate is retained.</p>
            throughput (int, optional): <p>Specifies the target throughput of the volume, in MiB/s. This parameter is valid only for <code>gp3</code> volumes. If you don't specify throughput and the volume remains <code>gp3</code>, the current throughput is retained.</p>
            client_token (str, optional): <p>Unique token to ensure idempotent volume modification, preventing duplicate volume modifications.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.conflict_exception.ConflictException: <p>Signals a conflict with the current state of the resource.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Indicates that a service quota has been exceeded.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.volume_modification_rate_exceeded_exception.VolumeModificationRateExceededException: <p>The volume has a previous modification that is still in progress, or has reached the limit of four modifications in a rolling 24-hour period. Wait for the current modification to finish, or wait until the time indicated in the error message, and then retry the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.modify_volume_request.ModifyVolumeRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.modify_volume_response.ModifyVolumeResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.modify_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.modify_volume.async_modify_volume(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.modify_volume

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.modify_volume.async_modify_volume(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_instances.types.modify_volume_request.ModifyVolumeRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_instances.types.modify_volume_request

            return (
                capo_workspaces_instances.types.modify_volume_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ModifyVolume", redact_input=_redact_input),
        )
        input_: capo_workspaces_instances.types.modify_volume_request.ModifyVolumeRequest = {
            "volume_id": volume_id
        }
        if size_in_gb is not None:
            input_["size_in_gb"] = size_in_gb
        if volume_type is not None:
            input_["volume_type"] = volume_type
        if iops is not None:
            input_["iops"] = iops
        if throughput is not None:
            input_["throughput"] = throughput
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
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        tags: "capo_workspaces_instances.types.tag_list.TagList",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> "capo_workspaces_instances.types.tag_resource_response.TagResourceResponse":
        """<p>Adds tags to a WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>Unique identifier of the WorkSpace Instance to tag.</p>
            tags (list[capo_workspaces_instances.types.tag.Tag]): <p>Tags to be added to the WorkSpace Instance.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_workspaces_instances.types.tag_resource_request.TagResourceRequest = {
            "workspace_instance_id": workspace_instance_id,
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
        workspace_instance_id: "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId",
        tag_keys: "capo_workspaces_instances.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncWorkspacesInstancesClientConfig] = None,
    ) -> (
        "capo_workspaces_instances.types.untag_resource_response.UntagResourceResponse"
    ):
        """<p>Removes tags from a WorkSpace Instance.</p>

        Args:
            workspace_instance_id (str): <p>Unique identifier of the WorkSpace Instance to untag.</p>
            tag_keys (list[str]): <p>Keys of tags to be removed.</p>

        Raises:
            capo_workspaces_instances.errors.access_denied_exception.AccessDeniedException: <p>Indicates insufficient permissions to perform the requested action.</p>
            capo_workspaces_instances.errors.internal_server_exception.InternalServerException: <p>Indicates an unexpected server-side error occurred.</p>
            capo_workspaces_instances.errors.resource_not_found_exception.ResourceNotFoundException: <p>Indicates the requested resource could not be found.</p>
            capo_workspaces_instances.errors.throttling_exception.ThrottlingException: <p>Indicates the request rate has exceeded limits.</p>
            capo_workspaces_instances.errors.validation_exception.ValidationException: <p>Indicates invalid input parameters in the request.</p>
            capo_workspaces_instances.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_instances.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_instances.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_0":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.aws_json1_0.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_workspaces_instances._operations.eucmi_frontend_api_service.rpcv2_cbor.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_workspaces_instances.types.untag_resource_request.UntagResourceRequest = {
            "workspace_instance_id": workspace_instance_id,
            "tag_keys": tag_keys,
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
