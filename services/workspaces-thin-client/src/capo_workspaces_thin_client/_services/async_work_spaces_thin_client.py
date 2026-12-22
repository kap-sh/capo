"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#ThinClient``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_workspaces_thin_client._auth._signers
import capo_workspaces_thin_client._auth._sigv4
from capo_workspaces_thin_client._auth._identity import Credentials
from capo_workspaces_thin_client._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_workspaces_thin_client._auth._zapros_handler import AuthMiddleware
from capo_workspaces_thin_client._pagination import resolve_path as _resolve_path
from capo_workspaces_thin_client._services._aws_config import aaws_config
from capo_workspaces_thin_client._services._pipeline import (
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
    import capo_workspaces_thin_client.types.arn
    import capo_workspaces_thin_client.types.client_token
    import capo_workspaces_thin_client.types.create_environment_request
    import capo_workspaces_thin_client.types.create_environment_response
    import capo_workspaces_thin_client.types.delete_device_request
    import capo_workspaces_thin_client.types.delete_device_response
    import capo_workspaces_thin_client.types.delete_environment_request
    import capo_workspaces_thin_client.types.delete_environment_response
    import capo_workspaces_thin_client.types.deregister_device_request
    import capo_workspaces_thin_client.types.deregister_device_response
    import capo_workspaces_thin_client.types.desktop_endpoint
    import capo_workspaces_thin_client.types.device_creation_tags_map
    import capo_workspaces_thin_client.types.device_id
    import capo_workspaces_thin_client.types.device_name
    import capo_workspaces_thin_client.types.device_summary
    import capo_workspaces_thin_client.types.environment_id
    import capo_workspaces_thin_client.types.environment_name
    import capo_workspaces_thin_client.types.environment_summary
    import capo_workspaces_thin_client.types.get_device_request
    import capo_workspaces_thin_client.types.get_device_response
    import capo_workspaces_thin_client.types.get_environment_request
    import capo_workspaces_thin_client.types.get_environment_response
    import capo_workspaces_thin_client.types.get_software_set_request
    import capo_workspaces_thin_client.types.get_software_set_response
    import capo_workspaces_thin_client.types.kms_key_arn
    import capo_workspaces_thin_client.types.list_devices_request
    import capo_workspaces_thin_client.types.list_devices_response
    import capo_workspaces_thin_client.types.list_environments_request
    import capo_workspaces_thin_client.types.list_environments_response
    import capo_workspaces_thin_client.types.list_software_sets_request
    import capo_workspaces_thin_client.types.list_software_sets_response
    import capo_workspaces_thin_client.types.list_tags_for_resource_request
    import capo_workspaces_thin_client.types.list_tags_for_resource_response
    import capo_workspaces_thin_client.types.maintenance_window
    import capo_workspaces_thin_client.types.max_results
    import capo_workspaces_thin_client.types.pagination_token
    import capo_workspaces_thin_client.types.software_set_id
    import capo_workspaces_thin_client.types.software_set_id_or_empty_string
    import capo_workspaces_thin_client.types.software_set_summary
    import capo_workspaces_thin_client.types.software_set_update_mode
    import capo_workspaces_thin_client.types.software_set_update_schedule
    import capo_workspaces_thin_client.types.software_set_validation_status
    import capo_workspaces_thin_client.types.tag_keys
    import capo_workspaces_thin_client.types.tag_resource_request
    import capo_workspaces_thin_client.types.tag_resource_response
    import capo_workspaces_thin_client.types.tags_map
    import capo_workspaces_thin_client.types.target_device_status
    import capo_workspaces_thin_client.types.untag_resource_request
    import capo_workspaces_thin_client.types.untag_resource_response
    import capo_workspaces_thin_client.types.update_device_request
    import capo_workspaces_thin_client.types.update_device_response
    import capo_workspaces_thin_client.types.update_environment_request
    import capo_workspaces_thin_client.types.update_environment_response
    import capo_workspaces_thin_client.types.update_software_set_request
    import capo_workspaces_thin_client.types.update_software_set_response


class AsyncWorkSpacesThinClientClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncWorkSpacesThinClientClient:
    """A client for the ``WorkSpacesThinClient`` service.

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
        self._config = AsyncWorkSpacesThinClientClientConfig(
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

    def operation_options(
        self,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncWorkSpacesThinClientClientConfig = config_overrides or {}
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

    async def create_environment(
        self,
        desktop_arn: "capo_workspaces_thin_client.types.arn.Arn",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        name: Optional[
            "capo_workspaces_thin_client.types.environment_name.EnvironmentName"
        ] = None,
        desktop_endpoint: Optional[
            "capo_workspaces_thin_client.types.desktop_endpoint.DesktopEndpoint"
        ] = None,
        software_set_update_schedule: Optional[
            "capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule"
        ] = None,
        maintenance_window: Optional[
            "capo_workspaces_thin_client.types.maintenance_window.MaintenanceWindow"
        ] = None,
        software_set_update_mode: Optional[
            "capo_workspaces_thin_client.types.software_set_update_mode.SoftwareSetUpdateMode"
        ] = None,
        desired_software_set_id: Optional[
            "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId"
        ] = None,
        kms_key_arn: Optional[
            "capo_workspaces_thin_client.types.kms_key_arn.KmsKeyArn"
        ] = None,
        client_token: Optional[
            "capo_workspaces_thin_client.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_workspaces_thin_client.types.tags_map.TagsMap"] = None,
        device_creation_tags: Optional[
            "capo_workspaces_thin_client.types.device_creation_tags_map.DeviceCreationTagsMap"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.create_environment_response.CreateEnvironmentResponse":
        """<p>Creates an environment for your thin client devices.</p>

        Args:
            name (str, optional): <p>The name for the environment.</p>
            desktop_arn (str): <p>The Amazon Resource Name (ARN) of the desktop to stream from Amazon WorkSpaces, WorkSpaces Secure Browser, or AppStream 2.0.</p>
            desktop_endpoint (str, optional): <p>The URL for the identity provider login (only for environments that use AppStream 2.0).</p>
            software_set_update_schedule (capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule, optional): <p>An option to define if software updates should be applied within a maintenance window.</p>
            maintenance_window (capo_workspaces_thin_client.types.maintenance_window.MaintenanceWindow, optional): <p>A specification for a time window to apply software updates.</p>
            software_set_update_mode (capo_workspaces_thin_client.types.software_set_update_mode.SoftwareSetUpdateMode, optional): <p>An option to define which software updates to apply.</p>
            desired_software_set_id (str, optional): <p>The ID of the software set to apply.</p>
            kms_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the Key Management Service key to use to encrypt the environment.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>ClientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>
            tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>
            device_creation_tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the newly created devices for this environment.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>Your request exceeds a service quota.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.create_environment_request.CreateEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.create_environment_response.CreateEnvironmentResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.create_environment

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.create_environment.async_create_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_thin_client.types.create_environment_request.CreateEnvironmentRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.create_environment_request

            return capo_workspaces_thin_client.types.create_environment_request.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_workspaces_thin_client.types.create_environment_response.CreateEnvironmentResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.create_environment_response

            return capo_workspaces_thin_client.types.create_environment_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "CreateEnvironment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_workspaces_thin_client.types.create_environment_request.CreateEnvironmentRequest = {
            "desktop_arn": desktop_arn
        }
        if name is not None:
            input_["name"] = name
        if desktop_endpoint is not None:
            input_["desktop_endpoint"] = desktop_endpoint
        if software_set_update_schedule is not None:
            input_["software_set_update_schedule"] = software_set_update_schedule
        if maintenance_window is not None:
            input_["maintenance_window"] = maintenance_window
        if software_set_update_mode is not None:
            input_["software_set_update_mode"] = software_set_update_mode
        if desired_software_set_id is not None:
            input_["desired_software_set_id"] = desired_software_set_id
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags
        if device_creation_tags is not None:
            input_["device_creation_tags"] = device_creation_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_device(
        self,
        id: "capo_workspaces_thin_client.types.device_id.DeviceId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        client_token: Optional[
            "capo_workspaces_thin_client.types.client_token.ClientToken"
        ] = None,
    ) -> (
        "capo_workspaces_thin_client.types.delete_device_response.DeleteDeviceResponse"
    ):
        """<p>Deletes a thin client device.</p>

        Args:
            id (str): <p>The ID of the device to delete.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>ClientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.delete_device_request.DeleteDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.delete_device_response.DeleteDeviceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.delete_device

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.delete_device.async_delete_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteDevice")
        )
        input_: capo_workspaces_thin_client.types.delete_device_request.DeleteDeviceRequest = {
            "id": id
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

    async def delete_environment(
        self,
        id: "capo_workspaces_thin_client.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        client_token: Optional[
            "capo_workspaces_thin_client.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.delete_environment_response.DeleteEnvironmentResponse":
        """<p>Deletes an environment.</p>

        Args:
            id (str): <p>The ID of the environment to delete.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>ClientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.delete_environment_request.DeleteEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.delete_environment_response.DeleteEnvironmentResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.delete_environment

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.delete_environment.async_delete_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteEnvironment")
        )
        input_: capo_workspaces_thin_client.types.delete_environment_request.DeleteEnvironmentRequest = {
            "id": id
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

    async def deregister_device(
        self,
        id: "capo_workspaces_thin_client.types.device_id.DeviceId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        target_device_status: Optional[
            "capo_workspaces_thin_client.types.target_device_status.TargetDeviceStatus"
        ] = None,
        client_token: Optional[
            "capo_workspaces_thin_client.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.deregister_device_response.DeregisterDeviceResponse":
        """<p>Deregisters a thin client device.</p>

        Args:
            id (str): <p>The ID of the device to deregister.</p>
            target_device_status (capo_workspaces_thin_client.types.target_device_status.TargetDeviceStatus, optional): <p>The desired new status for the device.</p>
            client_token (str, optional): <p>Specifies a unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This lets you safely retry the request without accidentally performing the same operation a second time. Passing the same value to a later call to an operation requires that you also pass the same value for all other parameters. We recommend that you use a <a href="https://wikipedia.org/wiki/Universally_unique_identifier">UUID type of value</a>.</p> <p>If you don't provide this value, then Amazon Web Services generates a random one for you.</p> <p>If you retry the operation with the same <code>ClientToken</code>, but with different parameters, the retry fails with an <code>IdempotentParameterMismatch</code> error.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.deregister_device_request.DeregisterDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.deregister_device_response.DeregisterDeviceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.deregister_device

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.deregister_device.async_deregister_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeregisterDevice")
        )
        input_: capo_workspaces_thin_client.types.deregister_device_request.DeregisterDeviceRequest = {
            "id": id
        }
        if target_device_status is not None:
            input_["target_device_status"] = target_device_status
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

    async def get_device(
        self,
        id: "capo_workspaces_thin_client.types.device_id.DeviceId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.get_device_response.GetDeviceResponse":
        """<p>Returns information for a thin client device.</p>

        Args:
            id (str): <p>The ID of the device for which to return information.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.get_device_request.GetDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.get_device_response.GetDeviceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.get_device

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.get_device.async_get_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces_thin_client.types.get_device_response.GetDeviceResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.get_device_response

            return (
                capo_workspaces_thin_client.types.get_device_response.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetDevice", redact_output=_redact_output),
        )
        input_: capo_workspaces_thin_client.types.get_device_request.GetDeviceRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_environment(
        self,
        id: "capo_workspaces_thin_client.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.get_environment_response.GetEnvironmentResponse":
        """<p>Returns information for an environment.</p>

        Args:
            id (str): <p>The ID of the environment for which to return information.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.get_environment_request.GetEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.get_environment_response.GetEnvironmentResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.get_environment

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.get_environment.async_get_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces_thin_client.types.get_environment_response.GetEnvironmentResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.get_environment_response

            return capo_workspaces_thin_client.types.get_environment_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetEnvironment", redact_output=_redact_output),
        )
        input_: capo_workspaces_thin_client.types.get_environment_request.GetEnvironmentRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_software_set(
        self,
        id: "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.get_software_set_response.GetSoftwareSetResponse":
        """<p>Returns information for a software set.</p>

        Args:
            id (str): <p>The ID of the software set for which to return information.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.get_software_set_request.GetSoftwareSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.get_software_set_response.GetSoftwareSetResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.get_software_set

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.get_software_set.async_get_software_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("GetSoftwareSet")
        )
        input_: capo_workspaces_thin_client.types.get_software_set_request.GetSoftwareSetRequest = {
            "id": id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_devices(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.list_devices_response.ListDevicesResponse":
        """<p>Returns a list of thin client devices.</p>

        Args:
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.list_devices_request.ListDevicesRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.list_devices_response.ListDevicesResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.list_devices

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.list_devices.async_list_devices(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces_thin_client.types.list_devices_response.ListDevicesResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.list_devices_response

            return capo_workspaces_thin_client.types.list_devices_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListDevices", redact_output=_redact_output),
        )
        input_: capo_workspaces_thin_client.types.list_devices_request.ListDevicesRequest = {}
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

    async def iter_list_devices(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> (
        "AsyncIterator[capo_workspaces_thin_client.types.device_summary.DeviceSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_devices(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("devices",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_environments(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.list_environments_response.ListEnvironmentsResponse":
        """<p>Returns a list of environments.</p>

        Args:
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.list_environments_request.ListEnvironmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.list_environments_response.ListEnvironmentsResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.list_environments

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.list_environments.async_list_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces_thin_client.types.list_environments_response.ListEnvironmentsResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.list_environments_response

            return capo_workspaces_thin_client.types.list_environments_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListEnvironments", redact_output=_redact_output),
        )
        input_: capo_workspaces_thin_client.types.list_environments_request.ListEnvironmentsRequest = {}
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

    async def iter_list_environments(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces_thin_client.types.environment_summary.EnvironmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_environments(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("environments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_software_sets(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.list_software_sets_response.ListSoftwareSetsResponse":
        """<p>Returns a list of software sets.</p>

        Args:
            next_token (str, optional): <p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>
            max_results (int, optional): <p>The maximum number of results that are returned per call. You can use <code>nextToken</code> to obtain further pages of results.</p> <p>This is only an upper limit. The actual number of results returned per call might be fewer than the specified maximum.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.list_software_sets_request.ListSoftwareSetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.list_software_sets_response.ListSoftwareSetsResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.list_software_sets

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.list_software_sets.async_list_software_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("ListSoftwareSets")
        )
        input_: capo_workspaces_thin_client.types.list_software_sets_request.ListSoftwareSetsRequest = {}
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

    async def iter_list_software_sets(
        self,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        next_token: Optional[
            "capo_workspaces_thin_client.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional[
            "capo_workspaces_thin_client.types.max_results.MaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_workspaces_thin_client.types.software_set_summary.SoftwareSetSummary]":
        _token = next_token
        while True:
            _response = await self.list_software_sets(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("software_sets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        resource_arn: str,
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns a list of tags for a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource for which you want to retrieve tags.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_workspaces_thin_client.types.list_tags_for_resource_response.ListTagsForResourceResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.list_tags_for_resource_response

            return capo_workspaces_thin_client.types.list_tags_for_resource_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("ListTagsForResource", redact_output=_redact_output),
        )
        input_: capo_workspaces_thin_client.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: str,
        tags: "capo_workspaces_thin_client.types.tags_map.TagsMap",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.tag_resource_response.TagResourceResponse":
        """<p>Assigns one or more tags (key-value pairs) to the specified resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to tag.</p>
            tags (dict[str, str]): <p>A map of the key-value pairs of the tag or tags to assign to the resource.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.tag_resource

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_thin_client.types.tag_resource_request.TagResourceRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.tag_resource_request

            return (
                capo_workspaces_thin_client.types.tag_resource_request.redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("TagResource", redact_input=_redact_input),
        )
        input_: capo_workspaces_thin_client.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: str,
        tag_keys: "capo_workspaces_thin_client.types.tag_keys.TagKeys",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes a tag or tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource that you want to untag.</p>
            tag_keys (list[str]): <p>The keys of the key-value pairs for the tag or tags you want to remove from the specified resource.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.untag_resource

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_thin_client.types.untag_resource_request.UntagResourceRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.untag_resource_request

            return capo_workspaces_thin_client.types.untag_resource_request.redact_sensitive(
                input_
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("UntagResource", redact_input=_redact_input),
        )
        input_: capo_workspaces_thin_client.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_device(
        self,
        id: "capo_workspaces_thin_client.types.device_id.DeviceId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        name: Optional[
            "capo_workspaces_thin_client.types.device_name.DeviceName"
        ] = None,
        desired_software_set_id: Optional[
            "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId"
        ] = None,
        software_set_update_schedule: Optional[
            "capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule"
        ] = None,
    ) -> (
        "capo_workspaces_thin_client.types.update_device_response.UpdateDeviceResponse"
    ):
        """<p>Updates a thin client device.</p>

        Args:
            id (str): <p>The ID of the device to update.</p>
            name (str, optional): <p>The name of the device to update.</p>
            desired_software_set_id (str, optional): <p>The ID of the software set to apply.</p>
            software_set_update_schedule (capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule, optional): <p>An option to define if software updates should be applied within a maintenance window.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.update_device_request.UpdateDeviceRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.update_device_response.UpdateDeviceResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.update_device

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.update_device.async_update_device(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_thin_client.types.update_device_request.UpdateDeviceRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.update_device_request

            return capo_workspaces_thin_client.types.update_device_request.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_workspaces_thin_client.types.update_device_response.UpdateDeviceResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.update_device_response

            return capo_workspaces_thin_client.types.update_device_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateDevice", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_workspaces_thin_client.types.update_device_request.UpdateDeviceRequest = {
            "id": id
        }
        if name is not None:
            input_["name"] = name
        if desired_software_set_id is not None:
            input_["desired_software_set_id"] = desired_software_set_id
        if software_set_update_schedule is not None:
            input_["software_set_update_schedule"] = software_set_update_schedule

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_environment(
        self,
        id: "capo_workspaces_thin_client.types.environment_id.EnvironmentId",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
        name: Optional[
            "capo_workspaces_thin_client.types.environment_name.EnvironmentName"
        ] = None,
        desktop_arn: Optional["capo_workspaces_thin_client.types.arn.Arn"] = None,
        desktop_endpoint: Optional[
            "capo_workspaces_thin_client.types.desktop_endpoint.DesktopEndpoint"
        ] = None,
        software_set_update_schedule: Optional[
            "capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule"
        ] = None,
        maintenance_window: Optional[
            "capo_workspaces_thin_client.types.maintenance_window.MaintenanceWindow"
        ] = None,
        software_set_update_mode: Optional[
            "capo_workspaces_thin_client.types.software_set_update_mode.SoftwareSetUpdateMode"
        ] = None,
        desired_software_set_id: Optional[
            "capo_workspaces_thin_client.types.software_set_id_or_empty_string.SoftwareSetIdOrEmptyString"
        ] = None,
        device_creation_tags: Optional[
            "capo_workspaces_thin_client.types.device_creation_tags_map.DeviceCreationTagsMap"
        ] = None,
    ) -> "capo_workspaces_thin_client.types.update_environment_response.UpdateEnvironmentResponse":
        """<p>Updates an environment.</p>

        Args:
            id (str): <p>The ID of the environment to update.</p>
            name (str, optional): <p>The name of the environment to update.</p>
            desktop_arn (str, optional): <p>The Amazon Resource Name (ARN) of the desktop to stream from Amazon WorkSpaces, WorkSpaces Secure Browser, or AppStream 2.0.</p>
            desktop_endpoint (str, optional): <p>The URL for the identity provider login (only for environments that use AppStream 2.0).</p>
            software_set_update_schedule (capo_workspaces_thin_client.types.software_set_update_schedule.SoftwareSetUpdateSchedule, optional): <p>An option to define if software updates should be applied within a maintenance window.</p>
            maintenance_window (capo_workspaces_thin_client.types.maintenance_window.MaintenanceWindow, optional): <p>A specification for a time window to apply software updates.</p>
            software_set_update_mode (capo_workspaces_thin_client.types.software_set_update_mode.SoftwareSetUpdateMode, optional): <p>An option to define which software updates to apply.</p>
            desired_software_set_id (str, optional): <p>The ID of the software set to apply.</p>
            device_creation_tags (dict[str, str], optional): <p>A map of the key-value pairs of the tag or tags to assign to the newly created devices for this environment.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.conflict_exception.ConflictException: <p>The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.update_environment_request.UpdateEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.update_environment_response.UpdateEnvironmentResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.update_environment

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.update_environment.async_update_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_workspaces_thin_client.types.update_environment_request.UpdateEnvironmentRequest",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.update_environment_request

            return capo_workspaces_thin_client.types.update_environment_request.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_workspaces_thin_client.types.update_environment_response.UpdateEnvironmentResponse",
        ) -> dict[str, Any]:
            import capo_workspaces_thin_client.types.update_environment_response

            return capo_workspaces_thin_client.types.update_environment_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "UpdateEnvironment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_workspaces_thin_client.types.update_environment_request.UpdateEnvironmentRequest = {
            "id": id
        }
        if name is not None:
            input_["name"] = name
        if desktop_arn is not None:
            input_["desktop_arn"] = desktop_arn
        if desktop_endpoint is not None:
            input_["desktop_endpoint"] = desktop_endpoint
        if software_set_update_schedule is not None:
            input_["software_set_update_schedule"] = software_set_update_schedule
        if maintenance_window is not None:
            input_["maintenance_window"] = maintenance_window
        if software_set_update_mode is not None:
            input_["software_set_update_mode"] = software_set_update_mode
        if desired_software_set_id is not None:
            input_["desired_software_set_id"] = desired_software_set_id
        if device_creation_tags is not None:
            input_["device_creation_tags"] = device_creation_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_software_set(
        self,
        id: "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId",
        validation_status: "capo_workspaces_thin_client.types.software_set_validation_status.SoftwareSetValidationStatus",
        *,
        config_overrides: Optional[AsyncWorkSpacesThinClientClientConfig] = None,
    ) -> "capo_workspaces_thin_client.types.update_software_set_response.UpdateSoftwareSetResponse":
        """<p>Updates a software set.</p>

        Args:
            id (str): <p>The ID of the software set to update.</p>
            validation_status (capo_workspaces_thin_client.types.software_set_validation_status.SoftwareSetValidationStatus): <p>An option to define if the software set has been validated.</p>

        Raises:
            capo_workspaces_thin_client.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_workspaces_thin_client.errors.internal_server_exception.InternalServerException: <p>The server encountered an internal error and is unable to complete the request.</p>
            capo_workspaces_thin_client.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request was not found.</p>
            capo_workspaces_thin_client.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_workspaces_thin_client.errors.validation_exception.ValidationException: <p>The input fails to satisfy the specified constraints.</p>
            capo_workspaces_thin_client.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_workspaces_thin_client.types.update_software_set_request.UpdateSoftwareSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_workspaces_thin_client.types.update_software_set_response.UpdateSoftwareSetResponse"
        ]:
            import capo_workspaces_thin_client._operations.thin_client.update_software_set

            (
                output,
                http_response,
            ) = await capo_workspaces_thin_client._operations.thin_client.update_software_set.async_update_software_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("UpdateSoftwareSet")
        )
        input_: capo_workspaces_thin_client.types.update_software_set_request.UpdateSoftwareSetRequest = {
            "id": id,
            "validation_status": validation_status,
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
