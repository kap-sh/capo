"""Generated from Smithy shape ``com.amazonaws.backupexternal#BackupExternal``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_backup_external._auth._signers
import capo_backup_external._auth._sigv4
from capo_backup_external._auth._identity import Credentials
from capo_backup_external._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_backup_external._auth._zapros_handler import AuthMiddleware
from capo_backup_external._pagination import resolve_path as _resolve_path
from capo_backup_external._resources.backup_external.appliance import AsyncAppliance
from capo_backup_external._resources.backup_external.appliance_node import (
    AsyncApplianceNode,
)
from capo_backup_external._resources.backup_external.resource_provider import (
    AsyncResourceProvider,
)
from capo_backup_external._resources.backup_external.resource_target import (
    AsyncResourceTarget,
)
from capo_backup_external._services._aws_config import aaws_config
from capo_backup_external._services._pipeline import (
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
    import capo_backup_external.types.agent_platform
    import capo_backup_external.types.appliance_arn
    import capo_backup_external.types.appliance_environment_type
    import capo_backup_external.types.appliance_list_member
    import capo_backup_external.types.appliance_network_configuration_for_create
    import capo_backup_external.types.appliance_network_configuration_for_update
    import capo_backup_external.types.appliance_node_list_member
    import capo_backup_external.types.appliance_operation_mode_for_update
    import capo_backup_external.types.associate_disk_input
    import capo_backup_external.types.associate_disk_output
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.client_token
    import capo_backup_external.types.create_appliance_input
    import capo_backup_external.types.create_appliance_output
    import capo_backup_external.types.create_resource_provider_input
    import capo_backup_external.types.create_resource_provider_output
    import capo_backup_external.types.delete_appliance_input
    import capo_backup_external.types.delete_appliance_output
    import capo_backup_external.types.delete_node_input
    import capo_backup_external.types.delete_node_output
    import capo_backup_external.types.delete_resource_provider_input
    import capo_backup_external.types.delete_resource_provider_output
    import capo_backup_external.types.delete_resource_target_input
    import capo_backup_external.types.delete_resource_target_output
    import capo_backup_external.types.disk_type
    import capo_backup_external.types.get_activation_credentials_input
    import capo_backup_external.types.get_activation_credentials_output
    import capo_backup_external.types.get_agent_download_input
    import capo_backup_external.types.get_agent_download_output
    import capo_backup_external.types.get_agent_upgrade_settings_input
    import capo_backup_external.types.get_agent_upgrade_settings_output
    import capo_backup_external.types.get_appliance_input
    import capo_backup_external.types.get_appliance_output
    import capo_backup_external.types.get_appliance_sizing_recommendation_input
    import capo_backup_external.types.get_appliance_sizing_recommendation_output
    import capo_backup_external.types.get_node_input
    import capo_backup_external.types.get_node_output
    import capo_backup_external.types.get_resource_provider_input
    import capo_backup_external.types.get_resource_provider_output
    import capo_backup_external.types.get_resource_target_input
    import capo_backup_external.types.get_resource_target_output
    import capo_backup_external.types.hour_of_day_utc
    import capo_backup_external.types.list_appliances_input
    import capo_backup_external.types.list_appliances_output
    import capo_backup_external.types.list_disks_disk_summary
    import capo_backup_external.types.list_disks_input
    import capo_backup_external.types.list_disks_output
    import capo_backup_external.types.list_nodes_input
    import capo_backup_external.types.list_nodes_output
    import capo_backup_external.types.list_resource_providers_input
    import capo_backup_external.types.list_resource_providers_output
    import capo_backup_external.types.list_resource_targets_input
    import capo_backup_external.types.list_resource_targets_output
    import capo_backup_external.types.list_tags_input
    import capo_backup_external.types.list_tags_output
    import capo_backup_external.types.next_token
    import capo_backup_external.types.node_arn
    import capo_backup_external.types.node_arn_list
    import capo_backup_external.types.put_agent_upgrade_settings_input
    import capo_backup_external.types.put_agent_upgrade_settings_output
    import capo_backup_external.types.resource_name
    import capo_backup_external.types.resource_provider_arn
    import capo_backup_external.types.resource_provider_configuration
    import capo_backup_external.types.resource_provider_list_item
    import capo_backup_external.types.resource_provider_type
    import capo_backup_external.types.resource_target_arn
    import capo_backup_external.types.resource_target_configuration
    import capo_backup_external.types.resource_target_configuration_source
    import capo_backup_external.types.resource_target_configurations
    import capo_backup_external.types.resource_target_list_item
    import capo_backup_external.types.resource_target_tag_key_to_sync_list
    import capo_backup_external.types.resource_target_tags_on_create
    import capo_backup_external.types.resource_target_type
    import capo_backup_external.types.role_arn
    import capo_backup_external.types.secret_configuration_arn
    import capo_backup_external.types.sizing_node_type
    import capo_backup_external.types.sizing_workload_list
    import capo_backup_external.types.start_resource_provider_agent_upgrade_input
    import capo_backup_external.types.start_resource_provider_agent_upgrade_output
    import capo_backup_external.types.start_resource_provider_migration_input
    import capo_backup_external.types.start_resource_provider_migration_output
    import capo_backup_external.types.start_resource_provider_sync_input
    import capo_backup_external.types.start_resource_provider_sync_output
    import capo_backup_external.types.tag_key_list
    import capo_backup_external.types.tag_resource_input
    import capo_backup_external.types.tag_resource_output
    import capo_backup_external.types.taggable_resource_arn
    import capo_backup_external.types.untag_resource_input
    import capo_backup_external.types.untag_resource_output
    import capo_backup_external.types.update_appliance_input
    import capo_backup_external.types.update_appliance_output
    import capo_backup_external.types.update_resource_provider_input
    import capo_backup_external.types.update_resource_provider_output
    import capo_backup_external.types.update_resource_target_input
    import capo_backup_external.types.update_resource_target_output
    import capo_backup_external.types.verify_nodes_input
    import capo_backup_external.types.verify_nodes_output


class AsyncBackupExternalClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncBackupExternalClient:
    """A client for the ``BackupExternal`` service.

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
        self._config = AsyncBackupExternalClientConfig(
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
        self.appliance = AsyncAppliance(self)
        self.appliance_node = AsyncApplianceNode(self)
        self.resource_provider = AsyncResourceProvider(self)
        self.resource_target = AsyncResourceTarget(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncBackupExternalClientConfig = config_overrides or {}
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

    async def associate_disk(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arn: "capo_backup_external.types.node_arn.NodeArn",
        disk_identifier: str,
        disk_type: "capo_backup_external.types.disk_type.DiskType",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.associate_disk_output.AssociateDiskOutput":
        """Associates a disk with the specified appliance node for data or metadata storage.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            node_arn (str): The Amazon Resource Name (ARN) of the appliance node.
            disk_identifier (str): The identifier of the disk attached to the appliance node.
            disk_type (capo_backup_external.types.disk_type.DiskType): The type of storage provided by the disk.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.associate_disk_input.AssociateDiskInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.associate_disk_output.AssociateDiskOutput"
        ]:
            import capo_backup_external._operations.backup_external.associate_disk

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.associate_disk.async_associate_disk(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateDisk")
        )
        input_: capo_backup_external.types.associate_disk_input.AssociateDiskInput = {
            "appliance_arn": appliance_arn,
            "node_arn": node_arn,
            "disk_identifier": disk_identifier,
            "disk_type": disk_type,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_appliance(
        self,
        *,
        appliance_name: str,
        environment_type: "capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType",
        appliance_iam_role_arn: "capo_backup_external.types.role_arn.RoleArn",
        node_fault_tolerance: int,
        network_configuration: "capo_backup_external.types.appliance_network_configuration_for_create.ApplianceNetworkConfigurationForCreate",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        client_token: Optional[
            "capo_backup_external.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_backup_external.types.aws_tag_map.AwsTagMap"] = None,
    ) -> "capo_backup_external.types.create_appliance_output.CreateApplianceOutput":
        """Creates an appliance with the specified network configuration and returns its activation information.

        Args:
            appliance_name (str): The name of the appliance.
            environment_type (capo_backup_external.types.appliance_environment_type.ApplianceEnvironmentType): The environment in which the appliance runs.
            appliance_iam_role_arn (str): The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance.
            node_fault_tolerance (int): The number of node failures that the appliance can tolerate.
            network_configuration (capo_backup_external.types.appliance_network_configuration_for_create.ApplianceNetworkConfigurationForCreate): The network configuration of the appliance.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure that the request is idempotent.
            tags (dict[str, str], optional): The tags to associate with the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.create_appliance_input.CreateApplianceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.create_appliance_output.CreateApplianceOutput"
        ]:
            import capo_backup_external._operations.backup_external.create_appliance

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.create_appliance.async_create_appliance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_backup_external.types.create_appliance_output.CreateApplianceOutput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.create_appliance_output

            return capo_backup_external.types.create_appliance_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateAppliance", redact_output=_redact_output),
        )
        input_: capo_backup_external.types.create_appliance_input.CreateApplianceInput = {
            "appliance_name": appliance_name,
            "environment_type": environment_type,
            "appliance_iam_role_arn": appliance_iam_role_arn,
            "node_fault_tolerance": node_fault_tolerance,
            "network_configuration": network_configuration,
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

    async def create_resource_provider(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        provider_configuration: "capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration",
        provider_type: "capo_backup_external.types.resource_provider_type.ResourceProviderType",
        target_configuration: "capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        client_token: Optional[
            "capo_backup_external.types.client_token.ClientToken"
        ] = None,
        name: Optional["capo_backup_external.types.resource_name.ResourceName"] = None,
        secret_configuration_arn: Optional[
            "capo_backup_external.types.secret_configuration_arn.SecretConfigurationArn"
        ] = None,
        tags: Optional["capo_backup_external.types.aws_tag_map.AwsTagMap"] = None,
        target_tags_on_create: Optional[
            "capo_backup_external.types.resource_target_tags_on_create.ResourceTargetTagsOnCreate"
        ] = None,
        target_tag_keys_to_sync: Optional[
            "capo_backup_external.types.resource_target_tag_key_to_sync_list.ResourceTargetTagKeyToSyncList"
        ] = None,
        auto_delete_not_found_targets_after_days: Optional[int] = None,
    ) -> "capo_backup_external.types.create_resource_provider_output.CreateResourceProviderOutput":
        """Creates a resource provider on the specified appliance with configuration for the provider and its resource targets.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure that the request is idempotent.
            name (str, optional): The name of the resource provider.
            provider_configuration (capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration): The configuration of the resource provider.
            provider_type (capo_backup_external.types.resource_provider_type.ResourceProviderType): The type of resource provider.
            secret_configuration_arn (str, optional): The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider.
            tags (dict[str, str], optional): The tags to associate with the resource provider.
            target_configuration (capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations): The default backup configurations for the resource provider's resource targets, by target type.
            target_tags_on_create (dict[str, str], optional): The tags to apply when the resource provider's resource targets are created.
            target_tag_keys_to_sync (list[str], optional): The tag keys whose values are synchronized from external resources to their resource targets.
            auto_delete_not_found_targets_after_days (int, optional): The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.create_resource_provider_input.CreateResourceProviderInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.create_resource_provider_output.CreateResourceProviderOutput"
        ]:
            import capo_backup_external._operations.backup_external.create_resource_provider

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.create_resource_provider.async_create_resource_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_backup_external.types.create_resource_provider_input.CreateResourceProviderInput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.create_resource_provider_input

            return capo_backup_external.types.create_resource_provider_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateResourceProvider", redact_input=_redact_input),
        )
        input_: capo_backup_external.types.create_resource_provider_input.CreateResourceProviderInput = {
            "appliance_arn": appliance_arn,
            "provider_configuration": provider_configuration,
            "provider_type": provider_type,
            "target_configuration": target_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if secret_configuration_arn is not None:
            input_["secret_configuration_arn"] = secret_configuration_arn
        if tags is not None:
            input_["tags"] = tags
        if target_tags_on_create is not None:
            input_["target_tags_on_create"] = target_tags_on_create
        if target_tag_keys_to_sync is not None:
            input_["target_tag_keys_to_sync"] = target_tag_keys_to_sync
        if auto_delete_not_found_targets_after_days is not None:
            input_["auto_delete_not_found_targets_after_days"] = (
                auto_delete_not_found_targets_after_days
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_appliance(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        force: Optional[bool] = None,
    ) -> "capo_backup_external.types.delete_appliance_output.DeleteApplianceOutput":
        """Deletes the specified appliance.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            force (bool, optional): Specifies whether to delete the appliance without waiting for the appliance to confirm the deletion. You can force deletion only when the appliance management status is `DISCONNECTED` or `DELETE_FAILED`.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.delete_appliance_input.DeleteApplianceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.delete_appliance_output.DeleteApplianceOutput"
        ]:
            import capo_backup_external._operations.backup_external.delete_appliance

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.delete_appliance.async_delete_appliance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAppliance")
        )
        input_: capo_backup_external.types.delete_appliance_input.DeleteApplianceInput = {
            "appliance_arn": appliance_arn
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

    async def delete_node(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arn: "capo_backup_external.types.node_arn.NodeArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.delete_node_output.DeleteNodeOutput":
        """Deletes the specified node from an appliance.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            node_arn (str): The Amazon Resource Name (ARN) of the appliance node.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.delete_node_input.DeleteNodeInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.delete_node_output.DeleteNodeOutput"
        ]:
            import capo_backup_external._operations.backup_external.delete_node

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.delete_node.async_delete_node(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNode")
        )
        input_: capo_backup_external.types.delete_node_input.DeleteNodeInput = {
            "appliance_arn": appliance_arn,
            "node_arn": node_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_provider(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.delete_resource_provider_output.DeleteResourceProviderOutput":
        """Deletes the specified resource provider.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.delete_resource_provider_input.DeleteResourceProviderInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.delete_resource_provider_output.DeleteResourceProviderOutput"
        ]:
            import capo_backup_external._operations.backup_external.delete_resource_provider

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.delete_resource_provider.async_delete_resource_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourceProvider")
        )
        input_: capo_backup_external.types.delete_resource_provider_input.DeleteResourceProviderInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_target(
        self,
        *,
        arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.delete_resource_target_output.DeleteResourceTargetOutput":
        """Deletes the specified resource target.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource target.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.delete_resource_target_input.DeleteResourceTargetInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.delete_resource_target_output.DeleteResourceTargetOutput"
        ]:
            import capo_backup_external._operations.backup_external.delete_resource_target

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.delete_resource_target.async_delete_resource_target(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourceTarget")
        )
        input_: capo_backup_external.types.delete_resource_target_input.DeleteResourceTargetInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_activation_credentials(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_activation_credentials_output.GetActivationCredentialsOutput":
        """Returns activation credentials and image information for the specified appliance.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_activation_credentials_input.GetActivationCredentialsInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_activation_credentials_output.GetActivationCredentialsOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_activation_credentials

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_activation_credentials.async_get_activation_credentials(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_backup_external.types.get_activation_credentials_output.GetActivationCredentialsOutput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.get_activation_credentials_output

            return capo_backup_external.types.get_activation_credentials_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetActivationCredentials", redact_output=_redact_output),
        )
        input_: capo_backup_external.types.get_activation_credentials_input.GetActivationCredentialsInput = {
            "appliance_arn": appliance_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_download(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        platform: "capo_backup_external.types.agent_platform.AgentPlatform",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_agent_download_output.GetAgentDownloadOutput":
        """Returns the agent installer download URL and version for the specified appliance and platform.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            platform (capo_backup_external.types.agent_platform.AgentPlatform): The platform and installation format for the agent download.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_agent_download_input.GetAgentDownloadInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_agent_download_output.GetAgentDownloadOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_agent_download

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_agent_download.async_get_agent_download(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_backup_external.types.get_agent_download_output.GetAgentDownloadOutput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.get_agent_download_output

            return (
                capo_backup_external.types.get_agent_download_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgentDownload", redact_output=_redact_output),
        )
        input_: capo_backup_external.types.get_agent_download_input.GetAgentDownloadInput = {
            "appliance_arn": appliance_arn,
            "platform": platform,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_upgrade_settings(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_agent_upgrade_settings_output.GetAgentUpgradeSettingsOutput":
        """Retrieves the current auto-upgrade settings for an appliance.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_agent_upgrade_settings_input.GetAgentUpgradeSettingsInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_agent_upgrade_settings_output.GetAgentUpgradeSettingsOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_agent_upgrade_settings

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_agent_upgrade_settings.async_get_agent_upgrade_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgentUpgradeSettings")
        )
        input_: capo_backup_external.types.get_agent_upgrade_settings_input.GetAgentUpgradeSettingsInput = {
            "appliance_arn": appliance_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_appliance(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_appliance_output.GetApplianceOutput":
        """Returns the configuration and status of the specified appliance. To retrieve the nodes belonging to the appliance, use ListNodes.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_appliance_input.GetApplianceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_appliance_output.GetApplianceOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_appliance

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_appliance.async_get_appliance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAppliance")
        )
        input_: capo_backup_external.types.get_appliance_input.GetApplianceInput = {
            "appliance_arn": appliance_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_appliance_sizing_recommendation(
        self,
        *,
        workloads: "capo_backup_external.types.sizing_workload_list.SizingWorkloadList",
        projection_years: int,
        node_type: "capo_backup_external.types.sizing_node_type.SizingNodeType",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        node_fault_tolerance: Optional[int] = None,
    ) -> "capo_backup_external.types.get_appliance_sizing_recommendation_output.GetApplianceSizingRecommendationOutput":
        """Returns appliance sizing recommendations for the specified workloads and projection period.

        Args:
            workloads (list[capo_backup_external.types.sizing_workload.SizingWorkload]): The workloads for which to calculate appliance sizing recommendations.
            projection_years (int): The number of years for which to calculate appliance sizing projections.
            node_fault_tolerance (int, optional): The number of node failures that the appliance can tolerate.
            node_type (capo_backup_external.types.sizing_node_type.SizingNodeType): The type of appliance node to use in the sizing calculation.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_appliance_sizing_recommendation_input.GetApplianceSizingRecommendationInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_appliance_sizing_recommendation_output.GetApplianceSizingRecommendationOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_appliance_sizing_recommendation

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_appliance_sizing_recommendation.async_get_appliance_sizing_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApplianceSizingRecommendation")
        )
        input_: capo_backup_external.types.get_appliance_sizing_recommendation_input.GetApplianceSizingRecommendationInput = {
            "workloads": workloads,
            "projection_years": projection_years,
            "node_type": node_type,
        }
        if node_fault_tolerance is not None:
            input_["node_fault_tolerance"] = node_fault_tolerance

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_node(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arn: "capo_backup_external.types.node_arn.NodeArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_node_output.GetNodeOutput":
        """Returns information about the specified appliance node.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            node_arn (str): The Amazon Resource Name (ARN) of the appliance node.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_node_input.GetNodeInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_node_output.GetNodeOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_node

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_node.async_get_node(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNode")
        )
        input_: capo_backup_external.types.get_node_input.GetNodeInput = {
            "appliance_arn": appliance_arn,
            "node_arn": node_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_provider(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.get_resource_provider_output.GetResourceProviderOutput":
        """Returns configuration, metadata, and status information for the specified resource provider.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_resource_provider_input.GetResourceProviderInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_resource_provider_output.GetResourceProviderOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_resource_provider

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_resource_provider.async_get_resource_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_backup_external.types.get_resource_provider_output.GetResourceProviderOutput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.get_resource_provider_output

            return capo_backup_external.types.get_resource_provider_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetResourceProvider", redact_output=_redact_output),
        )
        input_: capo_backup_external.types.get_resource_provider_input.GetResourceProviderInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_target(
        self,
        *,
        arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> (
        "capo_backup_external.types.get_resource_target_output.GetResourceTargetOutput"
    ):
        """Returns configuration, metadata, and status information for the specified resource target.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource target.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.get_resource_target_input.GetResourceTargetInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.get_resource_target_output.GetResourceTargetOutput"
        ]:
            import capo_backup_external._operations.backup_external.get_resource_target

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.get_resource_target.async_get_resource_target(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_backup_external.types.get_resource_target_output.GetResourceTargetOutput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.get_resource_target_output

            return (
                capo_backup_external.types.get_resource_target_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetResourceTarget", redact_output=_redact_output),
        )
        input_: capo_backup_external.types.get_resource_target_input.GetResourceTargetInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_appliances(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "capo_backup_external.types.list_appliances_output.ListAppliancesOutput":
        """Returns a list of appliances. Use the pagination token to retrieve additional results.

        Args:
            max_results (int, optional): The maximum number of results to return in a single response.
            next_token (str, optional): The token returned by a previous call to retrieve the next page of results.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_appliances_input.ListAppliancesInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_appliances_output.ListAppliancesOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_appliances

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_appliances.async_list_appliances(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAppliances")
        )
        input_: capo_backup_external.types.list_appliances_input.ListAppliancesInput = {}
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

    async def iter_list_appliances(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_backup_external.types.appliance_list_member.ApplianceListMember]":
        _token = next_token
        while True:
            _response = await self.list_appliances(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("appliances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_disks(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arn: "capo_backup_external.types.node_arn.NodeArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "capo_backup_external.types.list_disks_output.ListDisksOutput":
        """Returns a list of disks attached to the specified appliance node. Use the pagination token to retrieve additional results.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            node_arn (str): The Amazon Resource Name (ARN) of the appliance node.
            max_results (int, optional): The maximum number of results to return in a single response.
            next_token (str, optional): The token returned by a previous call to retrieve the next page of results.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_disks_input.ListDisksInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_disks_output.ListDisksOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_disks

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_disks.async_list_disks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDisks")
        )
        input_: capo_backup_external.types.list_disks_input.ListDisksInput = {
            "appliance_arn": appliance_arn,
            "node_arn": node_arn,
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

    async def iter_list_disks(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arn: "capo_backup_external.types.node_arn.NodeArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_backup_external.types.list_disks_disk_summary.ListDisksDiskSummary]":
        _token = next_token
        while True:
            _response = await self.list_disks(
                config_overrides=config_overrides,
                appliance_arn=appliance_arn,
                node_arn=node_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("disks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_nodes(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "capo_backup_external.types.list_nodes_output.ListNodesOutput":
        """Returns a list of nodes belonging to the specified appliance. Use the pagination token to retrieve additional results.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            max_results (int, optional): The maximum number of results to return in a single response.
            next_token (str, optional): The token returned by a previous call to retrieve the next page of results.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_nodes_input.ListNodesInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_nodes_output.ListNodesOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_nodes

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_nodes.async_list_nodes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNodes")
        )
        input_: capo_backup_external.types.list_nodes_input.ListNodesInput = {
            "appliance_arn": appliance_arn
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

    async def iter_list_nodes(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_backup_external.types.appliance_node_list_member.ApplianceNodeListMember]":
        _token = next_token
        while True:
            _response = await self.list_nodes(
                config_overrides=config_overrides,
                appliance_arn=appliance_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("nodes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_providers(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        appliance_arn: Optional[
            "capo_backup_external.types.appliance_arn.ApplianceArn"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
        resource_provider_type: Optional[
            "capo_backup_external.types.resource_provider_type.ResourceProviderType"
        ] = None,
    ) -> "capo_backup_external.types.list_resource_providers_output.ListResourceProvidersOutput":
        """Returns a list of resource providers, optionally filtered by appliance or provider type. Use the pagination token to retrieve additional results.

        Args:
            appliance_arn (str, optional): The Amazon Resource Name (ARN) of the appliance by which to filter the results.
            max_results (int, optional): The maximum number of results to return in a single response.
            next_token (str, optional): The token returned by a previous call to retrieve the next page of results.
            resource_provider_type (capo_backup_external.types.resource_provider_type.ResourceProviderType, optional): The resource provider type by which to filter the results.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_resource_providers_input.ListResourceProvidersInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_resource_providers_output.ListResourceProvidersOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_resource_providers

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_resource_providers.async_list_resource_providers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourceProviders")
        )
        input_: capo_backup_external.types.list_resource_providers_input.ListResourceProvidersInput = {}
        if appliance_arn is not None:
            input_["appliance_arn"] = appliance_arn
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_provider_type is not None:
            input_["resource_provider_type"] = resource_provider_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_resource_providers(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        appliance_arn: Optional[
            "capo_backup_external.types.appliance_arn.ApplianceArn"
        ] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
        resource_provider_type: Optional[
            "capo_backup_external.types.resource_provider_type.ResourceProviderType"
        ] = None,
    ) -> "AsyncIterator[capo_backup_external.types.resource_provider_list_item.ResourceProviderListItem]":
        _token = next_token
        while True:
            _response = await self.list_resource_providers(
                config_overrides=config_overrides,
                appliance_arn=appliance_arn,
                max_results=max_results,
                next_token=_token,
                resource_provider_type=resource_provider_type,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_resource_targets(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
        resource_provider_arn: Optional[
            "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
        ] = None,
        resource_target_type: Optional[
            "capo_backup_external.types.resource_target_type.ResourceTargetType"
        ] = None,
    ) -> "capo_backup_external.types.list_resource_targets_output.ListResourceTargetsOutput":
        """Returns a list of resource targets, optionally filtered by resource provider or target type. Use the pagination token to retrieve additional results.

        Args:
            max_results (int, optional): The maximum number of results to return in a single response.
            next_token (str, optional): The token returned by a previous call to retrieve the next page of results.
            resource_provider_arn (str, optional): The Amazon Resource Name (ARN) of the resource provider by which to filter the results.
            resource_target_type (capo_backup_external.types.resource_target_type.ResourceTargetType, optional): The resource target type by which to filter the results.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_resource_targets_input.ListResourceTargetsInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_resource_targets_output.ListResourceTargetsOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_resource_targets

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_resource_targets.async_list_resource_targets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListResourceTargets")
        )
        input_: capo_backup_external.types.list_resource_targets_input.ListResourceTargetsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_provider_arn is not None:
            input_["resource_provider_arn"] = resource_provider_arn
        if resource_target_type is not None:
            input_["resource_target_type"] = resource_target_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_resource_targets(
        self,
        *,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_backup_external.types.next_token.NextToken"] = None,
        resource_provider_arn: Optional[
            "capo_backup_external.types.resource_provider_arn.ResourceProviderArn"
        ] = None,
        resource_target_type: Optional[
            "capo_backup_external.types.resource_target_type.ResourceTargetType"
        ] = None,
    ) -> "AsyncIterator[capo_backup_external.types.resource_target_list_item.ResourceTargetListItem]":
        _token = next_token
        while True:
            _response = await self.list_resource_targets(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                resource_provider_arn=resource_provider_arn,
                resource_target_type=resource_target_type,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags(
        self,
        *,
        resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.list_tags_output.ListTagsOutput":
        """Returns the tags associated with the specified resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.list_tags_input.ListTagsInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.list_tags_output.ListTagsOutput"
        ]:
            import capo_backup_external._operations.backup_external.list_tags

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.list_tags.async_list_tags(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTags")
        )
        input_: capo_backup_external.types.list_tags_input.ListTagsInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_agent_upgrade_settings(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        enable_auto_upgrade: bool,
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        start_hour_utc: Optional[
            "capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"
        ] = None,
        end_hour_utc: Optional[
            "capo_backup_external.types.hour_of_day_utc.HourOfDayUtc"
        ] = None,
    ) -> "capo_backup_external.types.put_agent_upgrade_settings_output.PutAgentUpgradeSettingsOutput":
        """Configures per-appliance daily auto-upgrade settings. When `EnableAutoUpgrade` is true, `StartHourUtc` and `EndHourUtc` are required and define the daily UTC window during which the appliance may be upgraded automatically. The upgrade fires once daily at a random time within the configured window. Validation rules: - If EnableAutoUpgrade=true, StartHourUtc and EndHourUtc MUST both be provided. - If EnableAutoUpgrade=false, StartHourUtc and EndHourUtc are ignored. - Wrap-around is supported (e.g., StartHourUtc=22, EndHourUtc=4 means 10pm-4am UTC). - Window must be ≥1 hour (StartHourUtc != EndHourUtc).

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            enable_auto_upgrade (bool): Specifies whether automatic agent upgrades are enabled for the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.put_agent_upgrade_settings_input.PutAgentUpgradeSettingsInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.put_agent_upgrade_settings_output.PutAgentUpgradeSettingsOutput"
        ]:
            import capo_backup_external._operations.backup_external.put_agent_upgrade_settings

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.put_agent_upgrade_settings.async_put_agent_upgrade_settings(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutAgentUpgradeSettings")
        )
        input_: capo_backup_external.types.put_agent_upgrade_settings_input.PutAgentUpgradeSettingsInput = {
            "appliance_arn": appliance_arn,
            "enable_auto_upgrade": enable_auto_upgrade,
        }
        if start_hour_utc is not None:
            input_["start_hour_utc"] = start_hour_utc
        if end_hour_utc is not None:
            input_["end_hour_utc"] = end_hour_utc

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_resource_provider_agent_upgrade(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.start_resource_provider_agent_upgrade_output.StartResourceProviderAgentUpgradeOutput":
        """Starts an agent upgrade for the specified resource provider. Returns the date and time that the upgrade started.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.start_resource_provider_agent_upgrade_input.StartResourceProviderAgentUpgradeInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.start_resource_provider_agent_upgrade_output.StartResourceProviderAgentUpgradeOutput"
        ]:
            import capo_backup_external._operations.backup_external.start_resource_provider_agent_upgrade

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.start_resource_provider_agent_upgrade.async_start_resource_provider_agent_upgrade(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartResourceProviderAgentUpgrade")
        )
        input_: capo_backup_external.types.start_resource_provider_agent_upgrade_input.StartResourceProviderAgentUpgradeInput = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_resource_provider_migration(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        destination_appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.start_resource_provider_migration_output.StartResourceProviderMigrationOutput":
        """Starts migration of the specified resource provider to another appliance. Returns the date and time that migration started.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.
            destination_appliance_arn (str): The Amazon Resource Name (ARN) of the appliance to which the resource provider is migrated.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.start_resource_provider_migration_input.StartResourceProviderMigrationInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.start_resource_provider_migration_output.StartResourceProviderMigrationOutput"
        ]:
            import capo_backup_external._operations.backup_external.start_resource_provider_migration

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.start_resource_provider_migration.async_start_resource_provider_migration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartResourceProviderMigration")
        )
        input_: capo_backup_external.types.start_resource_provider_migration_input.StartResourceProviderMigrationInput = {
            "arn": arn,
            "destination_appliance_arn": destination_appliance_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_resource_provider_sync(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.start_resource_provider_sync_output.StartResourceProviderSyncOutput":
        """Starts synchronization of the resource targets for the specified resource provider. Returns the date and time that synchronization started.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.start_resource_provider_sync_input.StartResourceProviderSyncInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.start_resource_provider_sync_output.StartResourceProviderSyncOutput"
        ]:
            import capo_backup_external._operations.backup_external.start_resource_provider_sync

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.start_resource_provider_sync.async_start_resource_provider_sync(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartResourceProviderSync")
        )
        input_: capo_backup_external.types.start_resource_provider_sync_input.StartResourceProviderSyncInput = {
            "arn": arn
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
        resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_backup_external.types.aws_tag_map.AwsTagMap",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.tag_resource_output.TagResourceOutput":
        """Adds or updates tags on the specified resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.
            tags (dict[str, str]): The tags to add or update on the resource.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would exceed a service quota.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_backup_external._operations.backup_external.tag_resource

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_backup_external.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_backup_external.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.untag_resource_output.UntagResourceOutput":
        """Removes the specified tags from a resource.

        Args:
            resource_arn (str): The Amazon Resource Name (ARN) of the resource.
            tag_keys (list[str]): The keys of the tags to remove from the resource.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_backup_external._operations.backup_external.untag_resource

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_backup_external.types.untag_resource_input.UntagResourceInput = {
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

    async def update_appliance(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        appliance_name: Optional[str] = None,
        appliance_iam_role_arn: Optional[
            "capo_backup_external.types.role_arn.RoleArn"
        ] = None,
        node_fault_tolerance: Optional[int] = None,
        network_configuration: Optional[
            "capo_backup_external.types.appliance_network_configuration_for_update.ApplianceNetworkConfigurationForUpdate"
        ] = None,
        appliance_operation_mode: Optional[
            "capo_backup_external.types.appliance_operation_mode_for_update.ApplianceOperationModeForUpdate"
        ] = None,
    ) -> "capo_backup_external.types.update_appliance_output.UpdateApplianceOutput":
        """Updates the name, configuration, or operation mode of the specified appliance.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            appliance_name (str, optional): The name of the appliance.
            appliance_iam_role_arn (str, optional): The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance.
            node_fault_tolerance (int, optional): The number of node failures that the appliance can tolerate.
            network_configuration (capo_backup_external.types.appliance_network_configuration_for_update.ApplianceNetworkConfigurationForUpdate, optional): The network configuration of the appliance.
            appliance_operation_mode (capo_backup_external.types.appliance_operation_mode_for_update.ApplianceOperationModeForUpdate, optional): The operation mode of the appliance.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.update_appliance_input.UpdateApplianceInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.update_appliance_output.UpdateApplianceOutput"
        ]:
            import capo_backup_external._operations.backup_external.update_appliance

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.update_appliance.async_update_appliance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAppliance")
        )
        input_: capo_backup_external.types.update_appliance_input.UpdateApplianceInput = {
            "appliance_arn": appliance_arn
        }
        if appliance_name is not None:
            input_["appliance_name"] = appliance_name
        if appliance_iam_role_arn is not None:
            input_["appliance_iam_role_arn"] = appliance_iam_role_arn
        if node_fault_tolerance is not None:
            input_["node_fault_tolerance"] = node_fault_tolerance
        if network_configuration is not None:
            input_["network_configuration"] = network_configuration
        if appliance_operation_mode is not None:
            input_["appliance_operation_mode"] = appliance_operation_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_resource_provider(
        self,
        *,
        arn: "capo_backup_external.types.resource_provider_arn.ResourceProviderArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        name: Optional["capo_backup_external.types.resource_name.ResourceName"] = None,
        provider_configuration: Optional[
            "capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration"
        ] = None,
        secret_configuration_arn: Optional[
            "capo_backup_external.types.secret_configuration_arn.SecretConfigurationArn"
        ] = None,
        target_configuration: Optional[
            "capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations"
        ] = None,
        target_tags_on_create: Optional[
            "capo_backup_external.types.resource_target_tags_on_create.ResourceTargetTagsOnCreate"
        ] = None,
        target_tag_keys_to_sync: Optional[
            "capo_backup_external.types.resource_target_tag_key_to_sync_list.ResourceTargetTagKeyToSyncList"
        ] = None,
        auto_delete_not_found_targets_after_days: Optional[int] = None,
    ) -> "capo_backup_external.types.update_resource_provider_output.UpdateResourceProviderOutput":
        """Updates the configuration of the specified resource provider.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource provider.
            name (str, optional): The name of the resource provider.
            provider_configuration (capo_backup_external.types.resource_provider_configuration.ResourceProviderConfiguration, optional): The configuration of the resource provider.
            secret_configuration_arn (str, optional): The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider.
            target_configuration (capo_backup_external.types.resource_target_configurations.ResourceTargetConfigurations, optional): The default backup configurations for the resource provider's resource targets, by target type.
            target_tags_on_create (dict[str, str], optional): The tags to apply when the resource provider's resource targets are created.
            target_tag_keys_to_sync (list[str], optional): The tag keys whose values are synchronized from external resources to their resource targets.
            auto_delete_not_found_targets_after_days (int, optional): The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. Specify `-1` to disable automatic deletion.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.update_resource_provider_input.UpdateResourceProviderInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.update_resource_provider_output.UpdateResourceProviderOutput"
        ]:
            import capo_backup_external._operations.backup_external.update_resource_provider

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.update_resource_provider.async_update_resource_provider(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_backup_external.types.update_resource_provider_input.UpdateResourceProviderInput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.update_resource_provider_input

            return capo_backup_external.types.update_resource_provider_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateResourceProvider", redact_input=_redact_input),
        )
        input_: capo_backup_external.types.update_resource_provider_input.UpdateResourceProviderInput = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if provider_configuration is not None:
            input_["provider_configuration"] = provider_configuration
        if secret_configuration_arn is not None:
            input_["secret_configuration_arn"] = secret_configuration_arn
        if target_configuration is not None:
            input_["target_configuration"] = target_configuration
        if target_tags_on_create is not None:
            input_["target_tags_on_create"] = target_tags_on_create
        if target_tag_keys_to_sync is not None:
            input_["target_tag_keys_to_sync"] = target_tag_keys_to_sync
        if auto_delete_not_found_targets_after_days is not None:
            input_["auto_delete_not_found_targets_after_days"] = (
                auto_delete_not_found_targets_after_days
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_resource_target(
        self,
        *,
        arn: "capo_backup_external.types.resource_target_arn.ResourceTargetArn",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
        name: Optional["capo_backup_external.types.resource_name.ResourceName"] = None,
        target_configuration: Optional[
            "capo_backup_external.types.resource_target_configuration.ResourceTargetConfiguration"
        ] = None,
        target_configuration_source: Optional[
            "capo_backup_external.types.resource_target_configuration_source.ResourceTargetConfigurationSource"
        ] = None,
    ) -> "capo_backup_external.types.update_resource_target_output.UpdateResourceTargetOutput":
        """Updates the name or backup configuration of the specified resource target.

        Args:
            arn (str): The Amazon Resource Name (ARN) of the resource target.
            name (str, optional): The name of the resource target.
            target_configuration (capo_backup_external.types.resource_target_configuration.ResourceTargetConfiguration, optional): The backup configuration for the resource target.
            target_configuration_source (capo_backup_external.types.resource_target_configuration_source.ResourceTargetConfigurationSource, optional): The source of the resource target's backup configuration.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.update_resource_target_input.UpdateResourceTargetInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.update_resource_target_output.UpdateResourceTargetOutput"
        ]:
            import capo_backup_external._operations.backup_external.update_resource_target

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.update_resource_target.async_update_resource_target(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_backup_external.types.update_resource_target_input.UpdateResourceTargetInput",
        ) -> dict[str, Any]:
            import capo_backup_external.types.update_resource_target_input

            return capo_backup_external.types.update_resource_target_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateResourceTarget", redact_input=_redact_input),
        )
        input_: capo_backup_external.types.update_resource_target_input.UpdateResourceTargetInput = {
            "arn": arn
        }
        if name is not None:
            input_["name"] = name
        if target_configuration is not None:
            input_["target_configuration"] = target_configuration
        if target_configuration_source is not None:
            input_["target_configuration_source"] = target_configuration_source

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def verify_nodes(
        self,
        *,
        appliance_arn: "capo_backup_external.types.appliance_arn.ApplianceArn",
        node_arns: "capo_backup_external.types.node_arn_list.NodeArnList",
        config_overrides: Optional[AsyncBackupExternalClientConfig] = None,
    ) -> "capo_backup_external.types.verify_nodes_output.VerifyNodesOutput":
        """Verifies the specified nodes, which must have a status of `PENDING_VERIFICATION`, so that they can be added to the appliance. Returns the updated management status of each node.

        Args:
            appliance_arn (str): The Amazon Resource Name (ARN) of the appliance.
            node_arns (list[str]): The Amazon Resource Names (ARNs) of the appliance nodes to verify.

        Raises:
            capo_backup_external.errors.access_denied_exception.AccessDeniedException: The request was denied because you do not have permission to perform the requested operation.
            capo_backup_external.errors.conflict_exception.ConflictException: The request conflicts with the current state of the specified resource.
            capo_backup_external.errors.internal_server_exception.InternalServerException: The request failed because of an internal server error.
            capo_backup_external.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource was not found.
            capo_backup_external.errors.throttling_exception.ThrottlingException: The request was denied because the request rate is too high.
            capo_backup_external.errors.validation_exception.ValidationException: The request contains invalid parameters.
            capo_backup_external.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_backup_external.types.verify_nodes_input.VerifyNodesInput]",
        ) -> AsyncOperationResponse[
            "capo_backup_external.types.verify_nodes_output.VerifyNodesOutput"
        ]:
            import capo_backup_external._operations.backup_external.verify_nodes

            (
                output,
                http_response,
            ) = await capo_backup_external._operations.backup_external.verify_nodes.async_verify_nodes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("VerifyNodes")
        )
        input_: capo_backup_external.types.verify_nodes_input.VerifyNodesInput = {
            "appliance_arn": appliance_arn,
            "node_arns": node_arns,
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
