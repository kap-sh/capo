"""Generated from Smithy shape ``com.amazonaws.appstream#PhotonAdminProxyService``."""

import random
import time
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

import jmespath
from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_appstream._auth._signers
import capo_appstream._auth._sigv4
from capo_appstream._async import anysleep
from capo_appstream._auth._identity import Credentials
from capo_appstream._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_appstream._auth._zapros_handler import AuthMiddleware
from capo_appstream._pagination import resolve_path as _resolve_path
from capo_appstream._services._aws_config import aaws_config
from capo_appstream._services._pipeline import (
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
from capo_appstream._waiters import path_matches
from capo_appstream.errors import ServiceError, WaiterFailedError, WaiterTimeoutError

if TYPE_CHECKING:
    import capo_appstream.types.access_endpoint_list
    import capo_appstream.types.agent_access_config
    import capo_appstream.types.agent_access_config_for_update
    import capo_appstream.types.agent_software_version
    import capo_appstream.types.ami_name
    import capo_appstream.types.app_block_arn
    import capo_appstream.types.app_block_builder_attributes
    import capo_appstream.types.app_block_builder_platform_type
    import capo_appstream.types.app_catalog_config
    import capo_appstream.types.app_visibility
    import capo_appstream.types.application_attributes
    import capo_appstream.types.application_settings
    import capo_appstream.types.appstream_agent_version
    import capo_appstream.types.arn
    import capo_appstream.types.arn_list
    import capo_appstream.types.associate_app_block_builder_app_block_request
    import capo_appstream.types.associate_app_block_builder_app_block_result
    import capo_appstream.types.associate_application_fleet_request
    import capo_appstream.types.associate_application_fleet_result
    import capo_appstream.types.associate_application_to_entitlement_request
    import capo_appstream.types.associate_application_to_entitlement_result
    import capo_appstream.types.associate_fleet_request
    import capo_appstream.types.associate_fleet_result
    import capo_appstream.types.associate_software_to_image_builder_request
    import capo_appstream.types.associate_software_to_image_builder_result
    import capo_appstream.types.authentication_type
    import capo_appstream.types.aws_account_id
    import capo_appstream.types.aws_account_id_list
    import capo_appstream.types.batch_associate_user_stack_request
    import capo_appstream.types.batch_associate_user_stack_result
    import capo_appstream.types.batch_disassociate_user_stack_request
    import capo_appstream.types.batch_disassociate_user_stack_result
    import capo_appstream.types.boolean
    import capo_appstream.types.boolean_object
    import capo_appstream.types.certificate_based_auth_properties
    import capo_appstream.types.compute_capacity
    import capo_appstream.types.content_redirection
    import capo_appstream.types.copy_image_request
    import capo_appstream.types.copy_image_response
    import capo_appstream.types.create_app_block_builder_request
    import capo_appstream.types.create_app_block_builder_result
    import capo_appstream.types.create_app_block_builder_streaming_url_request
    import capo_appstream.types.create_app_block_builder_streaming_url_result
    import capo_appstream.types.create_app_block_request
    import capo_appstream.types.create_app_block_result
    import capo_appstream.types.create_application_request
    import capo_appstream.types.create_application_result
    import capo_appstream.types.create_directory_config_request
    import capo_appstream.types.create_directory_config_result
    import capo_appstream.types.create_entitlement_request
    import capo_appstream.types.create_entitlement_result
    import capo_appstream.types.create_export_image_task_request
    import capo_appstream.types.create_export_image_task_result
    import capo_appstream.types.create_fleet_request
    import capo_appstream.types.create_fleet_result
    import capo_appstream.types.create_image_builder_request
    import capo_appstream.types.create_image_builder_result
    import capo_appstream.types.create_image_builder_streaming_url_request
    import capo_appstream.types.create_image_builder_streaming_url_result
    import capo_appstream.types.create_imported_image_request
    import capo_appstream.types.create_imported_image_result
    import capo_appstream.types.create_stack_request
    import capo_appstream.types.create_stack_result
    import capo_appstream.types.create_streaming_url_request
    import capo_appstream.types.create_streaming_url_result
    import capo_appstream.types.create_theme_for_stack_request
    import capo_appstream.types.create_theme_for_stack_result
    import capo_appstream.types.create_updated_image_request
    import capo_appstream.types.create_updated_image_result
    import capo_appstream.types.create_usage_report_subscription_request
    import capo_appstream.types.create_usage_report_subscription_result
    import capo_appstream.types.create_user_request
    import capo_appstream.types.create_user_result
    import capo_appstream.types.delete_app_block_builder_request
    import capo_appstream.types.delete_app_block_builder_result
    import capo_appstream.types.delete_app_block_request
    import capo_appstream.types.delete_app_block_result
    import capo_appstream.types.delete_application_request
    import capo_appstream.types.delete_application_result
    import capo_appstream.types.delete_directory_config_request
    import capo_appstream.types.delete_directory_config_result
    import capo_appstream.types.delete_entitlement_request
    import capo_appstream.types.delete_entitlement_result
    import capo_appstream.types.delete_fleet_request
    import capo_appstream.types.delete_fleet_result
    import capo_appstream.types.delete_image_builder_request
    import capo_appstream.types.delete_image_builder_result
    import capo_appstream.types.delete_image_permissions_request
    import capo_appstream.types.delete_image_permissions_result
    import capo_appstream.types.delete_image_request
    import capo_appstream.types.delete_image_result
    import capo_appstream.types.delete_stack_request
    import capo_appstream.types.delete_stack_result
    import capo_appstream.types.delete_theme_for_stack_request
    import capo_appstream.types.delete_theme_for_stack_result
    import capo_appstream.types.delete_usage_report_subscription_request
    import capo_appstream.types.delete_usage_report_subscription_result
    import capo_appstream.types.delete_user_request
    import capo_appstream.types.delete_user_result
    import capo_appstream.types.describe_app_block_builder_app_block_associations_request
    import capo_appstream.types.describe_app_block_builder_app_block_associations_result
    import capo_appstream.types.describe_app_block_builders_request
    import capo_appstream.types.describe_app_block_builders_result
    import capo_appstream.types.describe_app_blocks_request
    import capo_appstream.types.describe_app_blocks_result
    import capo_appstream.types.describe_app_license_usage_request
    import capo_appstream.types.describe_app_license_usage_result
    import capo_appstream.types.describe_application_fleet_associations_request
    import capo_appstream.types.describe_application_fleet_associations_result
    import capo_appstream.types.describe_applications_request
    import capo_appstream.types.describe_applications_result
    import capo_appstream.types.describe_directory_configs_request
    import capo_appstream.types.describe_directory_configs_result
    import capo_appstream.types.describe_entitlements_request
    import capo_appstream.types.describe_entitlements_result
    import capo_appstream.types.describe_fleets_request
    import capo_appstream.types.describe_fleets_result
    import capo_appstream.types.describe_image_builders_request
    import capo_appstream.types.describe_image_builders_result
    import capo_appstream.types.describe_image_permissions_request
    import capo_appstream.types.describe_image_permissions_result
    import capo_appstream.types.describe_images_max_results
    import capo_appstream.types.describe_images_request
    import capo_appstream.types.describe_images_result
    import capo_appstream.types.describe_sessions_request
    import capo_appstream.types.describe_sessions_result
    import capo_appstream.types.describe_software_associations_request
    import capo_appstream.types.describe_software_associations_result
    import capo_appstream.types.describe_stacks_request
    import capo_appstream.types.describe_stacks_result
    import capo_appstream.types.describe_theme_for_stack_request
    import capo_appstream.types.describe_theme_for_stack_result
    import capo_appstream.types.describe_usage_report_subscriptions_request
    import capo_appstream.types.describe_usage_report_subscriptions_result
    import capo_appstream.types.describe_user_stack_associations_request
    import capo_appstream.types.describe_user_stack_associations_result
    import capo_appstream.types.describe_users_request
    import capo_appstream.types.describe_users_result
    import capo_appstream.types.description
    import capo_appstream.types.directory_name
    import capo_appstream.types.directory_name_list
    import capo_appstream.types.disable_user_request
    import capo_appstream.types.disable_user_result
    import capo_appstream.types.disassociate_app_block_builder_app_block_request
    import capo_appstream.types.disassociate_app_block_builder_app_block_result
    import capo_appstream.types.disassociate_application_fleet_request
    import capo_appstream.types.disassociate_application_fleet_result
    import capo_appstream.types.disassociate_application_from_entitlement_request
    import capo_appstream.types.disassociate_application_from_entitlement_result
    import capo_appstream.types.disassociate_fleet_request
    import capo_appstream.types.disassociate_fleet_result
    import capo_appstream.types.disassociate_software_from_image_builder_request
    import capo_appstream.types.disassociate_software_from_image_builder_result
    import capo_appstream.types.display_name
    import capo_appstream.types.domain_join_info
    import capo_appstream.types.drain_session_instance_request
    import capo_appstream.types.drain_session_instance_result
    import capo_appstream.types.embed_host_domains
    import capo_appstream.types.enable_user_request
    import capo_appstream.types.enable_user_result
    import capo_appstream.types.entitlement_attribute_list
    import capo_appstream.types.expire_session_request
    import capo_appstream.types.expire_session_result
    import capo_appstream.types.feedback_url
    import capo_appstream.types.filters
    import capo_appstream.types.fleet_attributes
    import capo_appstream.types.fleet_type
    import capo_appstream.types.get_export_image_task_request
    import capo_appstream.types.get_export_image_task_result
    import capo_appstream.types.image_builder_agent_access_config
    import capo_appstream.types.image_builder_agent_access_config_for_update
    import capo_appstream.types.image_builder_attributes
    import capo_appstream.types.image_import_description
    import capo_appstream.types.image_import_display_name
    import capo_appstream.types.image_permissions
    import capo_appstream.types.integer
    import capo_appstream.types.list_associated_fleets_request
    import capo_appstream.types.list_associated_fleets_result
    import capo_appstream.types.list_associated_stacks_request
    import capo_appstream.types.list_associated_stacks_result
    import capo_appstream.types.list_entitled_applications_request
    import capo_appstream.types.list_entitled_applications_result
    import capo_appstream.types.list_export_image_tasks_request
    import capo_appstream.types.list_export_image_tasks_result
    import capo_appstream.types.list_tags_for_resource_request
    import capo_appstream.types.list_tags_for_resource_response
    import capo_appstream.types.long
    import capo_appstream.types.max_results
    import capo_appstream.types.message_action
    import capo_appstream.types.name
    import capo_appstream.types.network_optimizer_configuration
    import capo_appstream.types.organizational_unit_distinguished_names_list
    import capo_appstream.types.packaging_type
    import capo_appstream.types.photon_ami_id
    import capo_appstream.types.platform_type
    import capo_appstream.types.platforms
    import capo_appstream.types.redirect_url
    import capo_appstream.types.region_name
    import capo_appstream.types.runtime_validation_config
    import capo_appstream.types.s3_location
    import capo_appstream.types.script_details
    import capo_appstream.types.service_account_credentials
    import capo_appstream.types.stack_attributes
    import capo_appstream.types.start_app_block_builder_request
    import capo_appstream.types.start_app_block_builder_result
    import capo_appstream.types.start_fleet_request
    import capo_appstream.types.start_fleet_result
    import capo_appstream.types.start_image_builder_request
    import capo_appstream.types.start_image_builder_result
    import capo_appstream.types.start_software_deployment_to_image_builder_request
    import capo_appstream.types.start_software_deployment_to_image_builder_result
    import capo_appstream.types.stop_app_block_builder_request
    import capo_appstream.types.stop_app_block_builder_result
    import capo_appstream.types.stop_fleet_request
    import capo_appstream.types.stop_fleet_result
    import capo_appstream.types.stop_image_builder_request
    import capo_appstream.types.stop_image_builder_result
    import capo_appstream.types.storage_connector_authentication
    import capo_appstream.types.storage_connector_list
    import capo_appstream.types.stream_view
    import capo_appstream.types.streaming_experience_settings
    import capo_appstream.types.streaming_url_user_id
    import capo_appstream.types.string
    import capo_appstream.types.string_list
    import capo_appstream.types.tag_key_list
    import capo_appstream.types.tag_resource_request
    import capo_appstream.types.tag_resource_response
    import capo_appstream.types.tags
    import capo_appstream.types.theme_attributes
    import capo_appstream.types.theme_footer_links
    import capo_appstream.types.theme_state
    import capo_appstream.types.theme_styling
    import capo_appstream.types.theme_title_text
    import capo_appstream.types.untag_resource_request
    import capo_appstream.types.untag_resource_response
    import capo_appstream.types.update_app_block_builder_request
    import capo_appstream.types.update_app_block_builder_result
    import capo_appstream.types.update_application_request
    import capo_appstream.types.update_application_result
    import capo_appstream.types.update_directory_config_request
    import capo_appstream.types.update_directory_config_result
    import capo_appstream.types.update_entitlement_request
    import capo_appstream.types.update_entitlement_result
    import capo_appstream.types.update_fleet_request
    import capo_appstream.types.update_fleet_result
    import capo_appstream.types.update_image_builder_request
    import capo_appstream.types.update_image_builder_result
    import capo_appstream.types.update_image_permissions_request
    import capo_appstream.types.update_image_permissions_result
    import capo_appstream.types.update_stack_request
    import capo_appstream.types.update_stack_result
    import capo_appstream.types.update_theme_for_stack_request
    import capo_appstream.types.update_theme_for_stack_result
    import capo_appstream.types.usb_device_filter_strings
    import capo_appstream.types.user_attribute_value
    import capo_appstream.types.user_id
    import capo_appstream.types.user_setting_list
    import capo_appstream.types.user_stack_association_list
    import capo_appstream.types.username
    import capo_appstream.types.uuid
    import capo_appstream.types.visibility_type
    import capo_appstream.types.volume_config
    import capo_appstream.types.vpc_config
    import capo_appstream.types.web_authn_redirection
    import capo_appstream.types.workspace_image_id


class AsyncAppStreamClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    protocol: Literal["awsJson1_1", "rpcv2Cbor"]
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAppStreamClient:
    """A client for the ``AppStream`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        protocol: The wire protocol to call the service with. ``"rpcv2Cbor"`` needs the ``cbor`` extra.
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
        protocol: Literal["awsJson1_1", "rpcv2Cbor"] = "awsJson1_1",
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
        self._config = AsyncAppStreamClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "protocol": protocol,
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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAppStreamClientConfig = config_overrides or {}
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
                "protocol", self._config.get("protocol", "awsJson1_1")
            ),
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

    async def associate_app_block_builder_app_block(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        app_block_builder_name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.associate_app_block_builder_app_block_result.AssociateAppBlockBuilderAppBlockResult":
        """<p>Associates the specified app block builder with the specified app block.</p>

        Args:
            app_block_arn (str, optional): <p>The ARN of the app block.</p>
            app_block_builder_name (str, optional): <p>The name of the app block builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.associate_app_block_builder_app_block_request.AssociateAppBlockBuilderAppBlockRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.associate_app_block_builder_app_block_result.AssociateAppBlockBuilderAppBlockResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_app_block_builder_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_app_block_builder_app_block.async_associate_app_block_builder_app_block(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_app_block_builder_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_app_block_builder_app_block.async_associate_app_block_builder_app_block(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAppBlockBuilderAppBlock")
        )
        input_: capo_appstream.types.associate_app_block_builder_app_block_request.AssociateAppBlockBuilderAppBlockRequest = {}
        if app_block_arn is not None:
            input_["app_block_arn"] = app_block_arn
        if app_block_builder_name is not None:
            input_["app_block_builder_name"] = app_block_builder_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_application_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.name.Name"] = None,
        application_arn: Optional["capo_appstream.types.arn.Arn"] = None,
    ) -> "capo_appstream.types.associate_application_fleet_result.AssociateApplicationFleetResult":
        """<p>Associates the specified application with the specified fleet. This is only supported for Elastic fleets.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet.</p>
            application_arn (str, optional): <p>The ARN of the application.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.associate_application_fleet_request.AssociateApplicationFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.associate_application_fleet_result.AssociateApplicationFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_application_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_application_fleet.async_associate_application_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_application_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_application_fleet.async_associate_application_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateApplicationFleet")
        )
        input_: capo_appstream.types.associate_application_fleet_request.AssociateApplicationFleetRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if application_arn is not None:
            input_["application_arn"] = application_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_application_to_entitlement(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        entitlement_name: Optional["capo_appstream.types.name.Name"] = None,
        application_identifier: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.associate_application_to_entitlement_result.AssociateApplicationToEntitlementResult":
        """<p>Associates an application to entitle.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack.</p>
            entitlement_name (str, optional): <p>The name of the entitlement.</p>
            application_identifier (str, optional): <p>The identifier of the application.</p>

        Raises:
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.associate_application_to_entitlement_request.AssociateApplicationToEntitlementRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.associate_application_to_entitlement_result.AssociateApplicationToEntitlementResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_application_to_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_application_to_entitlement.async_associate_application_to_entitlement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_application_to_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_application_to_entitlement.async_associate_application_to_entitlement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateApplicationToEntitlement")
        )
        input_: capo_appstream.types.associate_application_to_entitlement_request.AssociateApplicationToEntitlementRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if entitlement_name is not None:
            input_["entitlement_name"] = entitlement_name
        if application_identifier is not None:
            input_["application_identifier"] = application_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.string.String"] = None,
        stack_name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.associate_fleet_result.AssociateFleetResult":
        """<p>Associates the specified fleet with the specified stack.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet. </p>
            stack_name (str, optional): <p>The name of the stack.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.associate_fleet_request.AssociateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.associate_fleet_result.AssociateFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_fleet.async_associate_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_fleet.async_associate_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateFleet")
        )
        input_: capo_appstream.types.associate_fleet_request.AssociateFleetRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if stack_name is not None:
            input_["stack_name"] = stack_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_software_to_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        image_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        software_names: Optional["capo_appstream.types.string_list.StringList"] = None,
    ) -> "capo_appstream.types.associate_software_to_image_builder_result.AssociateSoftwareToImageBuilderResult":
        """<p>Associates license included application(s) with an existing image builder instance.</p>

        Args:
            image_builder_name (str, optional): <p>The name of the target image builder instance.</p>
            software_names (list[str], optional): <p>The list of license included applications to associate with the image builder.</p> <p>Possible values include the following:</p> <ul> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_64Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_64Bit</p> </li> </ul>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.associate_software_to_image_builder_request.AssociateSoftwareToImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.associate_software_to_image_builder_result.AssociateSoftwareToImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_software_to_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.associate_software_to_image_builder.async_associate_software_to_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_software_to_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.associate_software_to_image_builder.async_associate_software_to_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateSoftwareToImageBuilder")
        )
        input_: capo_appstream.types.associate_software_to_image_builder_request.AssociateSoftwareToImageBuilderRequest = {}
        if image_builder_name is not None:
            input_["image_builder_name"] = image_builder_name
        if software_names is not None:
            input_["software_names"] = software_names

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_associate_user_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_stack_associations: Optional[
            "capo_appstream.types.user_stack_association_list.UserStackAssociationList"
        ] = None,
    ) -> "capo_appstream.types.batch_associate_user_stack_result.BatchAssociateUserStackResult":
        """<p>Associates the specified users with the specified stacks. Users in a user pool cannot be assigned to stacks with fleets that are joined to an Active Directory domain.</p>

        Args:
            user_stack_associations (list[capo_appstream.types.user_stack_association.UserStackAssociation], optional): <p>The list of UserStackAssociation objects.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.batch_associate_user_stack_request.BatchAssociateUserStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.batch_associate_user_stack_result.BatchAssociateUserStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.batch_associate_user_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.batch_associate_user_stack.async_batch_associate_user_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.batch_associate_user_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.batch_associate_user_stack.async_batch_associate_user_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.batch_associate_user_stack_request.BatchAssociateUserStackRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.batch_associate_user_stack_request

            return capo_appstream.types.batch_associate_user_stack_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_appstream.types.batch_associate_user_stack_result.BatchAssociateUserStackResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.batch_associate_user_stack_result

            return capo_appstream.types.batch_associate_user_stack_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchAssociateUserStack",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appstream.types.batch_associate_user_stack_request.BatchAssociateUserStackRequest = {}
        if user_stack_associations is not None:
            input_["user_stack_associations"] = user_stack_associations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_disassociate_user_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_stack_associations: Optional[
            "capo_appstream.types.user_stack_association_list.UserStackAssociationList"
        ] = None,
    ) -> "capo_appstream.types.batch_disassociate_user_stack_result.BatchDisassociateUserStackResult":
        """<p>Disassociates the specified users from the specified stacks.</p>

        Args:
            user_stack_associations (list[capo_appstream.types.user_stack_association.UserStackAssociation], optional): <p>The list of UserStackAssociation objects.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.batch_disassociate_user_stack_request.BatchDisassociateUserStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.batch_disassociate_user_stack_result.BatchDisassociateUserStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.batch_disassociate_user_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.batch_disassociate_user_stack.async_batch_disassociate_user_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.batch_disassociate_user_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.batch_disassociate_user_stack.async_batch_disassociate_user_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.batch_disassociate_user_stack_request.BatchDisassociateUserStackRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.batch_disassociate_user_stack_request

            return capo_appstream.types.batch_disassociate_user_stack_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_appstream.types.batch_disassociate_user_stack_result.BatchDisassociateUserStackResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.batch_disassociate_user_stack_result

            return capo_appstream.types.batch_disassociate_user_stack_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "BatchDisassociateUserStack",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appstream.types.batch_disassociate_user_stack_request.BatchDisassociateUserStackRequest = {}
        if user_stack_associations is not None:
            input_["user_stack_associations"] = user_stack_associations

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def copy_image(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        source_image_name: Optional["capo_appstream.types.name.Name"] = None,
        destination_image_name: Optional["capo_appstream.types.name.Name"] = None,
        destination_region: Optional[
            "capo_appstream.types.region_name.RegionName"
        ] = None,
        destination_image_description: Optional[
            "capo_appstream.types.description.Description"
        ] = None,
    ) -> "capo_appstream.types.copy_image_response.CopyImageResponse":
        """<p>Copies the image within the same region or to a new region within the same AWS account. Note that any tags you added to the image will not be copied.</p>

        Args:
            source_image_name (str, optional): <p>The name of the image to copy.</p>
            destination_image_name (str, optional): <p>The name that the image will have when it is copied to the destination.</p>
            destination_region (str, optional): <p>The destination region to which the image will be copied. This parameter is required, even if you are copying an image within the same region.</p>
            destination_image_description (str, optional): <p>The description that the image will have when it is copied to the destination.</p>

        Raises:
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.copy_image_request.CopyImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.copy_image_response.CopyImageResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.copy_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.copy_image.async_copy_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.copy_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.copy_image.async_copy_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CopyImage")
        )
        input_: capo_appstream.types.copy_image_request.CopyImageRequest = {}
        if source_image_name is not None:
            input_["source_image_name"] = source_image_name
        if destination_image_name is not None:
            input_["destination_image_name"] = destination_image_name
        if destination_region is not None:
            input_["destination_region"] = destination_region
        if destination_image_description is not None:
            input_["destination_image_description"] = destination_image_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app_block(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        source_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        setup_script_details: Optional[
            "capo_appstream.types.script_details.ScriptDetails"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        post_setup_script_details: Optional[
            "capo_appstream.types.script_details.ScriptDetails"
        ] = None,
        packaging_type: Optional[
            "capo_appstream.types.packaging_type.PackagingType"
        ] = None,
    ) -> "capo_appstream.types.create_app_block_result.CreateAppBlockResult":
        """<p>Creates an app block.</p> <p>App blocks are a WorkSpaces Applications resource that stores the details about the virtual hard disk in an S3 bucket. It also stores the setup script with details about how to mount the virtual hard disk. The virtual hard disk includes the application binaries and other files necessary to launch your applications. Multiple applications can be assigned to a single app block.</p> <p>This is only supported for Elastic fleets.</p>

        Args:
            name (str, optional): <p>The name of the app block.</p>
            description (str, optional): <p>The description of the app block.</p>
            display_name (str, optional): <p>The display name of the app block. This is not displayed to the user.</p>
            source_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The source S3 location of the app block.</p>
            setup_script_details (capo_appstream.types.script_details.ScriptDetails, optional): <p>The setup script details of the app block. This must be provided for the <code>CUSTOM</code> PackagingType.</p>
            tags (dict[str, str], optional): <p>The tags assigned to the app block.</p>
            post_setup_script_details (capo_appstream.types.script_details.ScriptDetails, optional): <p>The post setup script details of the app block. This can only be provided for the <code>APPSTREAM2</code> PackagingType.</p>
            packaging_type (capo_appstream.types.packaging_type.PackagingType, optional): <p>The packaging type of the app block.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_app_block_request.CreateAppBlockRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_app_block_result.CreateAppBlockResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block.async_create_app_block(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block.async_create_app_block(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAppBlock")
        )
        input_: capo_appstream.types.create_app_block_request.CreateAppBlockRequest = {}
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if source_s3_location is not None:
            input_["source_s3_location"] = source_s3_location
        if setup_script_details is not None:
            input_["setup_script_details"] = setup_script_details
        if tags is not None:
            input_["tags"] = tags
        if post_setup_script_details is not None:
            input_["post_setup_script_details"] = post_setup_script_details
        if packaging_type is not None:
            input_["packaging_type"] = packaging_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app_block_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        platform: Optional[
            "capo_appstream.types.app_block_builder_platform_type.AppBlockBuilderPlatformType"
        ] = None,
        instance_type: Optional["capo_appstream.types.string.String"] = None,
        vpc_config: Optional["capo_appstream.types.vpc_config.VpcConfig"] = None,
        enable_default_internet_access: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        access_endpoints: Optional[
            "capo_appstream.types.access_endpoint_list.AccessEndpointList"
        ] = None,
        disable_imdsv1: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
    ) -> "capo_appstream.types.create_app_block_builder_result.CreateAppBlockBuilderResult":
        r"""<p>Creates an app block builder.</p>

        Args:
            name (str, optional): <p>The unique name for the app block builder.</p>
            description (str, optional): <p>The description of the app block builder.</p>
            display_name (str, optional): <p>The display name of the app block builder.</p>
            tags (dict[str, str], optional): <p>The tags to associate with the app block builder. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            platform (capo_appstream.types.app_block_builder_platform_type.AppBlockBuilderPlatformType, optional): <p>The platform of the app block builder.</p> <p> <code>WINDOWS_SERVER_2019</code> is the only valid value.</p>
            instance_type (str, optional): <p>The instance type to use when launching the app block builder. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> </ul>
            vpc_config (capo_appstream.types.vpc_config.VpcConfig, optional): <p>The VPC configuration for the app block builder.</p> <p>App block builders require that you specify at least two subnets in different availability zones.</p>
            enable_default_internet_access (bool, optional): <p>Enables or disables default internet access for the app block builder.</p>
            iam_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role to apply to the app block builder. To assume a role, the app block builder calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            access_endpoints (list[capo_appstream.types.access_endpoint.AccessEndpoint], optional): <p>The list of interface VPC endpoint (interface endpoint) objects. Administrators can connect to the app block builder only through the specified endpoints.</p>
            disable_imdsv1 (bool, optional): <p>Set to true to disable Instance Metadata Service Version 1 (IMDSv1) and enforce IMDSv2. Set to false to enable both IMDSv1 and IMDSv2.</p> <note> <p>Starting July 8, 2026, app block builders default to IMDSv2 only when this parameter is not explicitly set. To retain IMDSv1 access, explicitly set this parameter to false.</p> </note>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_app_block_builder_request.CreateAppBlockBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_app_block_builder_result.CreateAppBlockBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block_builder.async_create_app_block_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block_builder.async_create_app_block_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAppBlockBuilder")
        )
        input_: capo_appstream.types.create_app_block_builder_request.CreateAppBlockBuilderRequest = {}
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if tags is not None:
            input_["tags"] = tags
        if platform is not None:
            input_["platform"] = platform
        if instance_type is not None:
            input_["instance_type"] = instance_type
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if enable_default_internet_access is not None:
            input_["enable_default_internet_access"] = enable_default_internet_access
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if access_endpoints is not None:
            input_["access_endpoints"] = access_endpoints
        if disable_imdsv1 is not None:
            input_["disable_imdsv1"] = disable_imdsv1

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app_block_builder_streaming_url(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        app_block_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        validity: Optional["capo_appstream.types.long.Long"] = None,
    ) -> "capo_appstream.types.create_app_block_builder_streaming_url_result.CreateAppBlockBuilderStreamingURLResult":
        """<p>Creates a URL to start a create app block builder streaming session.</p>

        Args:
            app_block_builder_name (str, optional): <p>The name of the app block builder.</p>
            validity (int, optional): <p>The time that the streaming URL will be valid, in seconds. Specify a value between 1 and 604800 seconds. The default is 3600 seconds.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_app_block_builder_streaming_url_request.CreateAppBlockBuilderStreamingURLRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_app_block_builder_streaming_url_result.CreateAppBlockBuilderStreamingURLResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block_builder_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_app_block_builder_streaming_url.async_create_app_block_builder_streaming_url(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block_builder_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_app_block_builder_streaming_url.async_create_app_block_builder_streaming_url(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appstream.types.create_app_block_builder_streaming_url_result.CreateAppBlockBuilderStreamingURLResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_app_block_builder_streaming_url_result

            return capo_appstream.types.create_app_block_builder_streaming_url_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAppBlockBuilderStreamingURL", redact_output=_redact_output
            ),
        )
        input_: capo_appstream.types.create_app_block_builder_streaming_url_request.CreateAppBlockBuilderStreamingURLRequest = {}
        if app_block_builder_name is not None:
            input_["app_block_builder_name"] = app_block_builder_name
        if validity is not None:
            input_["validity"] = validity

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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        icon_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        launch_path: Optional["capo_appstream.types.string.String"] = None,
        working_directory: Optional["capo_appstream.types.string.String"] = None,
        launch_parameters: Optional["capo_appstream.types.string.String"] = None,
        platforms: Optional["capo_appstream.types.platforms.Platforms"] = None,
        instance_families: Optional[
            "capo_appstream.types.string_list.StringList"
        ] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
    ) -> "capo_appstream.types.create_application_result.CreateApplicationResult":
        """<p>Creates an application.</p> <p>Applications are a WorkSpaces Applications resource that stores the details about how to launch applications on Elastic fleet streaming instances. An application consists of the launch details, icon, and display name. Applications are associated with an app block that contains the application binaries and other files. The applications assigned to an Elastic fleet are the applications users can launch. </p> <p>This is only supported for Elastic fleets.</p>

        Args:
            name (str, optional): <p>The name of the application. This name is visible to users when display name is not specified.</p>
            display_name (str, optional): <p>The display name of the application. This name is visible to users in the application catalog.</p>
            description (str, optional): <p>The description of the application.</p>
            icon_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The location in S3 of the application icon.</p>
            launch_path (str, optional): <p>The launch path of the application.</p>
            working_directory (str, optional): <p>The working directory of the application.</p>
            launch_parameters (str, optional): <p>The launch parameters of the application.</p>
            platforms (list[capo_appstream.types.platform_type.PlatformType], optional): <p>The platforms the application supports. WINDOWS_SERVER_2019, AMAZON_LINUX2 and UBUNTU_PRO_2404 are supported for Elastic fleets.</p>
            instance_families (list[str], optional): <p>The instance families the application supports. Valid values are GENERAL_PURPOSE and GRAPHICS_G4.</p>
            app_block_arn (str, optional): <p>The app block ARN to which the application should be associated</p>
            tags (dict[str, str], optional): <p>The tags assigned to the application.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_application_request.CreateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_application_result.CreateApplicationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_application.async_create_application(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_application.async_create_application(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApplication")
        )
        input_: capo_appstream.types.create_application_request.CreateApplicationRequest = {}
        if name is not None:
            input_["name"] = name
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if icon_s3_location is not None:
            input_["icon_s3_location"] = icon_s3_location
        if launch_path is not None:
            input_["launch_path"] = launch_path
        if working_directory is not None:
            input_["working_directory"] = working_directory
        if launch_parameters is not None:
            input_["launch_parameters"] = launch_parameters
        if platforms is not None:
            input_["platforms"] = platforms
        if instance_families is not None:
            input_["instance_families"] = instance_families
        if app_block_arn is not None:
            input_["app_block_arn"] = app_block_arn
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_directory_config(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        directory_name: Optional[
            "capo_appstream.types.directory_name.DirectoryName"
        ] = None,
        organizational_unit_distinguished_names: Optional[
            "capo_appstream.types.organizational_unit_distinguished_names_list.OrganizationalUnitDistinguishedNamesList"
        ] = None,
        service_account_credentials: Optional[
            "capo_appstream.types.service_account_credentials.ServiceAccountCredentials"
        ] = None,
        certificate_based_auth_properties: Optional[
            "capo_appstream.types.certificate_based_auth_properties.CertificateBasedAuthProperties"
        ] = None,
    ) -> "capo_appstream.types.create_directory_config_result.CreateDirectoryConfigResult":
        """<p>Creates a Directory Config object in WorkSpaces Applications. This object includes the configuration information required to join fleets and image builders to Microsoft Active Directory domains.</p>

        Args:
            directory_name (str, optional): <p>The fully qualified name of the directory (for example, corp.example.com).</p>
            organizational_unit_distinguished_names (list[str], optional): <p>The distinguished names of the organizational units for computer accounts.</p>
            service_account_credentials (capo_appstream.types.service_account_credentials.ServiceAccountCredentials, optional): <p>The credentials for the service account used by the fleet or image builder to connect to the directory.</p>
            certificate_based_auth_properties (capo_appstream.types.certificate_based_auth_properties.CertificateBasedAuthProperties, optional): <p>The certificate-based authentication properties used to authenticate SAML 2.0 Identity Provider (IdP) user identities to Active Directory domain-joined streaming instances. Fallback is turned on by default when certificate-based authentication is <b>Enabled</b> . Fallback allows users to log in using their AD domain password if certificate-based authentication is unsuccessful, or to unlock a desktop lock screen. <b>Enabled_no_directory_login_fallback</b> enables certificate-based authentication, but does not allow users to log in using their AD domain password. Users will be disconnected to re-authenticate using certificates.</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_directory_config_request.CreateDirectoryConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_directory_config_result.CreateDirectoryConfigResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_directory_config.async_create_directory_config(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_directory_config.async_create_directory_config(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.create_directory_config_request.CreateDirectoryConfigRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_directory_config_request

            return (
                capo_appstream.types.create_directory_config_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_appstream.types.create_directory_config_result.CreateDirectoryConfigResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_directory_config_result

            return (
                capo_appstream.types.create_directory_config_result._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateDirectoryConfig",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appstream.types.create_directory_config_request.CreateDirectoryConfigRequest = {}
        if directory_name is not None:
            input_["directory_name"] = directory_name
        if organizational_unit_distinguished_names is not None:
            input_["organizational_unit_distinguished_names"] = (
                organizational_unit_distinguished_names
            )
        if service_account_credentials is not None:
            input_["service_account_credentials"] = service_account_credentials
        if certificate_based_auth_properties is not None:
            input_["certificate_based_auth_properties"] = (
                certificate_based_auth_properties
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_entitlement(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        app_visibility: Optional[
            "capo_appstream.types.app_visibility.AppVisibility"
        ] = None,
        attributes: Optional[
            "capo_appstream.types.entitlement_attribute_list.EntitlementAttributeList"
        ] = None,
    ) -> "capo_appstream.types.create_entitlement_result.CreateEntitlementResult":
        """<p>Creates a new entitlement. Entitlements control access to specific applications within a stack, based on user attributes. Entitlements apply to SAML 2.0 federated user identities. WorkSpaces Applications user pool and streaming URL users are entitled to all applications in a stack. Entitlements don't apply to the desktop stream view application, or to applications managed by a dynamic app provider using the Dynamic Application Framework.</p>

        Args:
            name (str, optional): <p>The name of the entitlement.</p>
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>
            description (str, optional): <p>The description of the entitlement.</p>
            app_visibility (capo_appstream.types.app_visibility.AppVisibility, optional): <p>Specifies whether all or selected apps are entitled.</p>
            attributes (list[capo_appstream.types.entitlement_attribute.EntitlementAttribute], optional): <p>The attributes of the entitlement.</p>

        Raises:
            capo_appstream.errors.entitlement_already_exists_exception.EntitlementAlreadyExistsException: <p>The entitlement already exists.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_entitlement_request.CreateEntitlementRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_entitlement_result.CreateEntitlementResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_entitlement.async_create_entitlement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_entitlement.async_create_entitlement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEntitlement")
        )
        input_: capo_appstream.types.create_entitlement_request.CreateEntitlementRequest = {}
        if name is not None:
            input_["name"] = name
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if description is not None:
            input_["description"] = description
        if app_visibility is not None:
            input_["app_visibility"] = app_visibility
        if attributes is not None:
            input_["attributes"] = attributes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_export_image_task(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        image_name: Optional["capo_appstream.types.name.Name"] = None,
        ami_name: Optional["capo_appstream.types.ami_name.AmiName"] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        tag_specifications: Optional["capo_appstream.types.tags.Tags"] = None,
        ami_description: Optional[
            "capo_appstream.types.description.Description"
        ] = None,
    ) -> "capo_appstream.types.create_export_image_task_result.CreateExportImageTaskResult":
        """<p>Creates a task to export a WorkSpaces Applications image to an EC2 AMI. This allows you to use your customized WorkSpaces Applications images with other AWS services or for backup purposes.</p>

        Args:
            image_name (str, optional): <p>The name of the WorkSpaces Applications image to export. The image must be in an available state and owned by your account.</p>
            ami_name (str, optional): <p>The name for the exported EC2 AMI. This is a required field that must be unique within your account and region.</p>
            iam_role_arn (str, optional): <p>The ARN of the IAM role that allows WorkSpaces Applications to create the AMI. The role must have permissions to copy images, describe images, and create tags, with a trust relationship allowing appstream.amazonaws.com to assume the role.</p>
            tag_specifications (dict[str, str], optional): <p>The tags to apply to the exported AMI. These tags help you organize and manage your EC2 AMIs.</p>
            ami_description (str, optional): <p>An optional description for the exported AMI. This description will be applied to the resulting EC2 AMI.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_export_image_task_request.CreateExportImageTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_export_image_task_result.CreateExportImageTaskResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_export_image_task

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_export_image_task.async_create_export_image_task(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_export_image_task

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_export_image_task.async_create_export_image_task(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateExportImageTask")
        )
        input_: capo_appstream.types.create_export_image_task_request.CreateExportImageTaskRequest = {}
        if image_name is not None:
            input_["image_name"] = image_name
        if ami_name is not None:
            input_["ami_name"] = ami_name
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if tag_specifications is not None:
            input_["tag_specifications"] = tag_specifications
        if ami_description is not None:
            input_["ami_description"] = ami_description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        image_name: Optional["capo_appstream.types.name.Name"] = None,
        image_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        instance_type: Optional["capo_appstream.types.string.String"] = None,
        fleet_type: Optional["capo_appstream.types.fleet_type.FleetType"] = None,
        compute_capacity: Optional[
            "capo_appstream.types.compute_capacity.ComputeCapacity"
        ] = None,
        vpc_config: Optional["capo_appstream.types.vpc_config.VpcConfig"] = None,
        max_user_duration_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        disconnect_timeout_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        enable_default_internet_access: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        domain_join_info: Optional[
            "capo_appstream.types.domain_join_info.DomainJoinInfo"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        idle_disconnect_timeout_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        stream_view: Optional["capo_appstream.types.stream_view.StreamView"] = None,
        platform: Optional["capo_appstream.types.platform_type.PlatformType"] = None,
        max_concurrent_sessions: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        usb_device_filter_strings: Optional[
            "capo_appstream.types.usb_device_filter_strings.UsbDeviceFilterStrings"
        ] = None,
        session_script_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        max_sessions_per_instance: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        disable_imdsv1: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        root_volume_config: Optional[
            "capo_appstream.types.volume_config.VolumeConfig"
        ] = None,
    ) -> "capo_appstream.types.create_fleet_result.CreateFleetResult":
        r"""<p>Creates a fleet. A fleet consists of streaming instances that your users access for their applications and desktops.</p>

        Args:
            name (str, optional): <p>A unique name for the fleet.</p>
            image_name (str, optional): <p>The name of the image used to create the fleet.</p>
            image_arn (str, optional): <p>The ARN of the public, private, or shared image to use.</p>
            instance_type (str, optional): <p>The instance type to use when launching fleet instances. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> <li> <p>stream.compute.large</p> </li> <li> <p>stream.compute.xlarge</p> </li> <li> <p>stream.compute.2xlarge</p> </li> <li> <p>stream.compute.4xlarge</p> </li> <li> <p>stream.compute.8xlarge</p> </li> <li> <p>stream.memory.large</p> </li> <li> <p>stream.memory.xlarge</p> </li> <li> <p>stream.memory.2xlarge</p> </li> <li> <p>stream.memory.4xlarge</p> </li> <li> <p>stream.memory.8xlarge</p> </li> <li> <p>stream.memory.z1d.large</p> </li> <li> <p>stream.memory.z1d.xlarge</p> </li> <li> <p>stream.memory.z1d.2xlarge</p> </li> <li> <p>stream.memory.z1d.3xlarge</p> </li> <li> <p>stream.memory.z1d.6xlarge</p> </li> <li> <p>stream.memory.z1d.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.xlarge</p> </li> <li> <p>stream.graphics.g4dn.2xlarge</p> </li> <li> <p>stream.graphics.g4dn.4xlarge</p> </li> <li> <p>stream.graphics.g4dn.8xlarge</p> </li> <li> <p>stream.graphics.g4dn.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.16xlarge</p> </li> <li> <p>stream.graphics.g5.xlarge</p> </li> <li> <p>stream.graphics.g5.2xlarge</p> </li> <li> <p>stream.graphics.g5.4xlarge</p> </li> <li> <p>stream.graphics.g5.8xlarge</p> </li> <li> <p>stream.graphics.g5.12xlarge</p> </li> <li> <p>stream.graphics.g5.16xlarge</p> </li> <li> <p>stream.graphics.g5.24xlarge</p> </li> <li> <p>stream.graphics.g6.xlarge</p> </li> <li> <p>stream.graphics.g6.2xlarge</p> </li> <li> <p>stream.graphics.g6.4xlarge</p> </li> <li> <p>stream.graphics.g6.8xlarge</p> </li> <li> <p>stream.graphics.g6.16xlarge</p> </li> <li> <p>stream.graphics.g6.12xlarge</p> </li> <li> <p>stream.graphics.g6.24xlarge</p> </li> <li> <p>stream.graphics.gr6.4xlarge</p> </li> <li> <p>stream.graphics.gr6.8xlarge</p> </li> <li> <p>stream.graphics.g6f.large</p> </li> <li> <p>stream.graphics.g6f.xlarge</p> </li> <li> <p>stream.graphics.g6f.2xlarge</p> </li> <li> <p>stream.graphics.g6f.4xlarge</p> </li> <li> <p>stream.graphics.gr6f.4xlarge</p> </li> <li> <p>stream.graphics.g7.2xlarge</p> </li> <li> <p>stream.graphics.g7.4xlarge</p> </li> <li> <p>stream.graphics.g7.8xlarge</p> </li> <li> <p>stream.graphics.g7.12xlarge</p> </li> <li> <p>stream.graphics.g7.24xlarge</p> </li> <li> <p>stream.graphics.g7.48xlarge</p> </li> </ul> <p>The following instance types are available for Elastic fleets:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> </ul>
            fleet_type (capo_appstream.types.fleet_type.FleetType, optional): <p>The fleet type.</p> <dl> <dt>ALWAYS_ON</dt> <dd> <p>Provides users with instant-on access to their apps. You are charged for all running instances in your fleet, even if no users are streaming apps.</p> </dd> <dt>ON_DEMAND</dt> <dd> <p>Provide users with access to applications after they connect, which takes one to two minutes. You are charged for instance streaming when users are connected and a small hourly fee for instances that are not streaming apps.</p> </dd> </dl>
            compute_capacity (capo_appstream.types.compute_capacity.ComputeCapacity, optional): <p>The desired capacity for the fleet. This is not allowed for Elastic fleets. For Elastic fleets, specify MaxConcurrentSessions instead.</p>
            vpc_config (capo_appstream.types.vpc_config.VpcConfig, optional): <p>The VPC configuration for the fleet. This is required for Elastic fleets, but not required for other fleet types. Elastic fleets require that you specify at least two subnets in different availability zones.</p>
            max_user_duration_in_seconds (int, optional): <p>The maximum amount of time that a streaming session can remain active, in seconds. If users are still connected to a streaming instance five minutes before this limit is reached, they are prompted to save any open documents before being disconnected. After this time elapses, the instance is terminated and replaced by a new instance.</p> <p>Specify a value between 600 and 432000.</p>
            disconnect_timeout_in_seconds (int, optional): <p>The amount of time that a streaming session remains active after users disconnect. If users try to reconnect to the streaming session after a disconnection or network interruption within this time interval, they are connected to their previous session. Otherwise, they are connected to a new session with a new streaming instance. </p> <p>Specify a value between 60 and 432000.</p>
            description (str, optional): <p>The description to display.</p>
            display_name (str, optional): <p>The fleet name to display.</p>
            enable_default_internet_access (bool, optional): <p>Enables or disables default internet access for the fleet.</p>
            domain_join_info (capo_appstream.types.domain_join_info.DomainJoinInfo, optional): <p>The name of the directory and organizational unit (OU) to use to join the fleet to a Microsoft Active Directory domain. This is not allowed for Elastic fleets. </p>
            tags (dict[str, str], optional): <p>The tags to associate with the fleet. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            idle_disconnect_timeout_in_seconds (int, optional): <p>The amount of time that users can be idle (inactive) before they are disconnected from their streaming session and the <code>DisconnectTimeoutInSeconds</code> time interval begins. Users are notified before they are disconnected due to inactivity. If they try to reconnect to the streaming session before the time interval specified in <code>DisconnectTimeoutInSeconds</code> elapses, they are connected to their previous session. Users are considered idle when they stop providing keyboard or mouse input during their streaming session. File uploads and downloads, audio in, audio out, and pixels changing do not qualify as user activity. If users continue to be idle after the time interval in <code>IdleDisconnectTimeoutInSeconds</code> elapses, they are disconnected.</p> <p>To prevent users from being disconnected due to inactivity, specify a value of 0. Otherwise, specify a value between 60 and 36000. The default value is 0.</p> <note> <p>If you enable this feature, we recommend that you specify a value that corresponds exactly to a whole number of minutes (for example, 60, 120, and 180). If you don't do this, the value is rounded to the nearest minute. For example, if you specify a value of 70, users are disconnected after 1 minute of inactivity. If you specify a value that is at the midpoint between two different minutes, the value is rounded up. For example, if you specify a value of 90, users are disconnected after 2 minutes of inactivity. </p> </note>
            iam_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role to apply to the fleet. To assume a role, a fleet instance calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            stream_view (capo_appstream.types.stream_view.StreamView, optional): <p>The WorkSpaces Applications view that is displayed to your users when they stream from the fleet. When <code>APP</code> is specified, only the windows of applications opened by users display. When <code>DESKTOP</code> is specified, the standard desktop that is provided by the operating system displays.</p> <p>The default value is <code>APP</code>.</p>
            platform (capo_appstream.types.platform_type.PlatformType, optional): <p>The fleet platform. WINDOWS_SERVER_2019, AMAZON_LINUX2 and UBUNTU_PRO_2404 are supported for Elastic fleets. </p>
            max_concurrent_sessions (int, optional): <p>The maximum concurrent sessions of the Elastic fleet. This is required for Elastic fleets, and not allowed for other fleet types.</p>
            usb_device_filter_strings (list[str], optional): <p>The USB device filter strings that specify which USB devices a user can redirect to the fleet streaming session, when using the Windows native client. This is allowed but not required for Elastic fleets.</p>
            session_script_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The S3 location of the session scripts configuration zip file. This only applies to Elastic fleets.</p>
            max_sessions_per_instance (int, optional): <p>The maximum number of user sessions on an instance. This only applies to multi-session fleets.</p>
            disable_imdsv1 (bool, optional): <p>Set to true to disable Instance Metadata Service Version 1 (IMDSv1) and enforce IMDSv2. Set to false to enable both IMDSv1 and IMDSv2.</p> <note> <p>Starting July 8, 2026, resources default to IMDSv2 only when this parameter is not explicitly set, if the fleet uses a compatible image or is an elastic fleet. A compatible image uses a base image or managed image update released on or after January 16, 2024. Elastic fleets always use compatible base images. To retain IMDSv1 access, explicitly set this parameter to false.</p> </note>
            root_volume_config (capo_appstream.types.volume_config.VolumeConfig, optional): <p>The configuration for the root volume of fleet instances. Use this to customize storage capacity from 200 GB up to 500 GB based on your application requirements.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_fleet_request.CreateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_fleet_result.CreateFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_fleet.async_create_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_fleet.async_create_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateFleet")
        )
        input_: capo_appstream.types.create_fleet_request.CreateFleetRequest = {}
        if name is not None:
            input_["name"] = name
        if image_name is not None:
            input_["image_name"] = image_name
        if image_arn is not None:
            input_["image_arn"] = image_arn
        if instance_type is not None:
            input_["instance_type"] = instance_type
        if fleet_type is not None:
            input_["fleet_type"] = fleet_type
        if compute_capacity is not None:
            input_["compute_capacity"] = compute_capacity
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if max_user_duration_in_seconds is not None:
            input_["max_user_duration_in_seconds"] = max_user_duration_in_seconds
        if disconnect_timeout_in_seconds is not None:
            input_["disconnect_timeout_in_seconds"] = disconnect_timeout_in_seconds
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if enable_default_internet_access is not None:
            input_["enable_default_internet_access"] = enable_default_internet_access
        if domain_join_info is not None:
            input_["domain_join_info"] = domain_join_info
        if tags is not None:
            input_["tags"] = tags
        if idle_disconnect_timeout_in_seconds is not None:
            input_["idle_disconnect_timeout_in_seconds"] = (
                idle_disconnect_timeout_in_seconds
            )
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if stream_view is not None:
            input_["stream_view"] = stream_view
        if platform is not None:
            input_["platform"] = platform
        if max_concurrent_sessions is not None:
            input_["max_concurrent_sessions"] = max_concurrent_sessions
        if usb_device_filter_strings is not None:
            input_["usb_device_filter_strings"] = usb_device_filter_strings
        if session_script_s3_location is not None:
            input_["session_script_s3_location"] = session_script_s3_location
        if max_sessions_per_instance is not None:
            input_["max_sessions_per_instance"] = max_sessions_per_instance
        if disable_imdsv1 is not None:
            input_["disable_imdsv1"] = disable_imdsv1
        if root_volume_config is not None:
            input_["root_volume_config"] = root_volume_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        image_name: Optional["capo_appstream.types.string.String"] = None,
        image_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        instance_type: Optional["capo_appstream.types.string.String"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        vpc_config: Optional["capo_appstream.types.vpc_config.VpcConfig"] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        enable_default_internet_access: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        domain_join_info: Optional[
            "capo_appstream.types.domain_join_info.DomainJoinInfo"
        ] = None,
        appstream_agent_version: Optional[
            "capo_appstream.types.appstream_agent_version.AppstreamAgentVersion"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        access_endpoints: Optional[
            "capo_appstream.types.access_endpoint_list.AccessEndpointList"
        ] = None,
        root_volume_config: Optional[
            "capo_appstream.types.volume_config.VolumeConfig"
        ] = None,
        disable_imdsv1: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        softwares_to_install: Optional[
            "capo_appstream.types.string_list.StringList"
        ] = None,
        softwares_to_uninstall: Optional[
            "capo_appstream.types.string_list.StringList"
        ] = None,
        agent_access_config: Optional[
            "capo_appstream.types.image_builder_agent_access_config.ImageBuilderAgentAccessConfig"
        ] = None,
    ) -> "capo_appstream.types.create_image_builder_result.CreateImageBuilderResult":
        r"""<p>Creates an image builder. An image builder is a virtual machine that is used to create an image.</p> <p>The initial state of the builder is <code>PENDING</code>. When it is ready, the state is <code>RUNNING</code>.</p>

        Args:
            name (str, optional): <p>A unique name for the image builder.</p>
            image_name (str, optional): <p>The name of the image used to create the image builder.</p>
            image_arn (str, optional): <p>The ARN of the public, private, or shared image to use.</p>
            instance_type (str, optional): <p>The instance type to use when launching the image builder. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.compute.large</p> </li> <li> <p>stream.compute.xlarge</p> </li> <li> <p>stream.compute.2xlarge</p> </li> <li> <p>stream.compute.4xlarge</p> </li> <li> <p>stream.compute.8xlarge</p> </li> <li> <p>stream.memory.large</p> </li> <li> <p>stream.memory.xlarge</p> </li> <li> <p>stream.memory.2xlarge</p> </li> <li> <p>stream.memory.4xlarge</p> </li> <li> <p>stream.memory.8xlarge</p> </li> <li> <p>stream.memory.z1d.large</p> </li> <li> <p>stream.memory.z1d.xlarge</p> </li> <li> <p>stream.memory.z1d.2xlarge</p> </li> <li> <p>stream.memory.z1d.3xlarge</p> </li> <li> <p>stream.memory.z1d.6xlarge</p> </li> <li> <p>stream.memory.z1d.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.xlarge</p> </li> <li> <p>stream.graphics.g4dn.2xlarge</p> </li> <li> <p>stream.graphics.g4dn.4xlarge</p> </li> <li> <p>stream.graphics.g4dn.8xlarge</p> </li> <li> <p>stream.graphics.g4dn.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.16xlarge</p> </li> <li> <p>stream.graphics.g5.xlarge</p> </li> <li> <p>stream.graphics.g5.2xlarge</p> </li> <li> <p>stream.graphics.g5.4xlarge</p> </li> <li> <p>stream.graphics.g5.8xlarge</p> </li> <li> <p>stream.graphics.g5.16xlarge</p> </li> <li> <p>stream.graphics.g5.12xlarge</p> </li> <li> <p>stream.graphics.g5.24xlarge</p> </li> <li> <p>stream.graphics.g6.xlarge</p> </li> <li> <p>stream.graphics.g6.2xlarge</p> </li> <li> <p>stream.graphics.g6.4xlarge</p> </li> <li> <p>stream.graphics.g6.8xlarge</p> </li> <li> <p>stream.graphics.g6.16xlarge</p> </li> <li> <p>stream.graphics.g6.12xlarge</p> </li> <li> <p>stream.graphics.g6.24xlarge</p> </li> <li> <p>stream.graphics.gr6.4xlarge</p> </li> <li> <p>stream.graphics.gr6.8xlarge</p> </li> <li> <p>stream.graphics.g6f.large</p> </li> <li> <p>stream.graphics.g6f.xlarge</p> </li> <li> <p>stream.graphics.g6f.2xlarge</p> </li> <li> <p>stream.graphics.g6f.4xlarge</p> </li> <li> <p>stream.graphics.gr6f.4xlarge</p> </li> <li> <p>stream.graphics.g7.2xlarge</p> </li> <li> <p>stream.graphics.g7.4xlarge</p> </li> <li> <p>stream.graphics.g7.8xlarge</p> </li> <li> <p>stream.graphics.g7.12xlarge</p> </li> <li> <p>stream.graphics.g7.24xlarge</p> </li> <li> <p>stream.graphics.g7.48xlarge</p> </li> </ul>
            description (str, optional): <p>The description to display.</p>
            display_name (str, optional): <p>The image builder name to display.</p>
            vpc_config (capo_appstream.types.vpc_config.VpcConfig, optional): <p>The VPC configuration for the image builder. You can specify only one subnet.</p>
            iam_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role to apply to the image builder. To assume a role, the image builder calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            enable_default_internet_access (bool, optional): <p>Enables or disables default internet access for the image builder.</p>
            domain_join_info (capo_appstream.types.domain_join_info.DomainJoinInfo, optional): <p>The name of the directory and organizational unit (OU) to use to join the image builder to a Microsoft Active Directory domain. </p>
            appstream_agent_version (str, optional): <p>The version of the WorkSpaces Applications agent to use for this image builder. To use the latest version of the WorkSpaces Applications agent, specify [LATEST]. </p>
            tags (dict[str, str], optional): <p>The tags to associate with the image builder. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            access_endpoints (list[capo_appstream.types.access_endpoint.AccessEndpoint], optional): <p>The list of interface VPC endpoint (interface endpoint) objects. Administrators can connect to the image builder only through the specified endpoints.</p>
            root_volume_config (capo_appstream.types.volume_config.VolumeConfig, optional): <p>The configuration for the root volume of the image builder. Use this to customize storage capacity from 200 GB up to 500 GB based on your application installation requirements.</p>
            disable_imdsv1 (bool, optional): <p>Set to true to disable Instance Metadata Service Version 1 (IMDSv1) and enforce IMDSv2. Set to false to enable both IMDSv1 and IMDSv2.</p> <note> <p>Starting July 8, 2026, resources created with compatible images default to IMDSv2 only when this parameter is not explicitly set. A compatible image uses a base image or managed image update released on or after January 16, 2024. To retain IMDSv1 access, explicitly set this parameter to false.</p> </note>
            softwares_to_install (list[str], optional): <p>The list of license included applications to install on the image builder during creation.</p> <p>Possible values include the following:</p> <ul> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_64Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_64Bit</p> </li> </ul>
            softwares_to_uninstall (list[str], optional): <p>The list of license included applications to uninstall from the image builder during creation.</p> <p>Possible values include the following:</p> <ul> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_64Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_64Bit</p> </li> </ul>
            agent_access_config (capo_appstream.types.image_builder_agent_access_config.ImageBuilderAgentAccessConfig, optional): <p>The configuration for agent access on the image builder. If specified, agent access is enabled for the image builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_image_builder_request.CreateImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_image_builder_result.CreateImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_image_builder.async_create_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_image_builder.async_create_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateImageBuilder")
        )
        input_: capo_appstream.types.create_image_builder_request.CreateImageBuilderRequest = {}
        if name is not None:
            input_["name"] = name
        if image_name is not None:
            input_["image_name"] = image_name
        if image_arn is not None:
            input_["image_arn"] = image_arn
        if instance_type is not None:
            input_["instance_type"] = instance_type
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if enable_default_internet_access is not None:
            input_["enable_default_internet_access"] = enable_default_internet_access
        if domain_join_info is not None:
            input_["domain_join_info"] = domain_join_info
        if appstream_agent_version is not None:
            input_["appstream_agent_version"] = appstream_agent_version
        if tags is not None:
            input_["tags"] = tags
        if access_endpoints is not None:
            input_["access_endpoints"] = access_endpoints
        if root_volume_config is not None:
            input_["root_volume_config"] = root_volume_config
        if disable_imdsv1 is not None:
            input_["disable_imdsv1"] = disable_imdsv1
        if softwares_to_install is not None:
            input_["softwares_to_install"] = softwares_to_install
        if softwares_to_uninstall is not None:
            input_["softwares_to_uninstall"] = softwares_to_uninstall
        if agent_access_config is not None:
            input_["agent_access_config"] = agent_access_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_image_builder_streaming_url(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
        validity: Optional["capo_appstream.types.long.Long"] = None,
    ) -> "capo_appstream.types.create_image_builder_streaming_url_result.CreateImageBuilderStreamingURLResult":
        """<p>Creates a URL to start an image builder streaming session.</p>

        Args:
            name (str, optional): <p>The name of the image builder.</p>
            validity (int, optional): <p>The time that the streaming URL will be valid, in seconds. Specify a value between 1 and 604800 seconds. The default is 3600 seconds.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_image_builder_streaming_url_request.CreateImageBuilderStreamingURLRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_image_builder_streaming_url_result.CreateImageBuilderStreamingURLResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_image_builder_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_image_builder_streaming_url.async_create_image_builder_streaming_url(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_image_builder_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_image_builder_streaming_url.async_create_image_builder_streaming_url(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appstream.types.create_image_builder_streaming_url_result.CreateImageBuilderStreamingURLResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_image_builder_streaming_url_result

            return capo_appstream.types.create_image_builder_streaming_url_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateImageBuilderStreamingURL", redact_output=_redact_output
            ),
        )
        input_: capo_appstream.types.create_image_builder_streaming_url_request.CreateImageBuilderStreamingURLRequest = {}
        if name is not None:
            input_["name"] = name
        if validity is not None:
            input_["validity"] = validity

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_imported_image(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        source_ami_id: Optional[
            "capo_appstream.types.photon_ami_id.PhotonAmiId"
        ] = None,
        workspace_image_id: Optional[
            "capo_appstream.types.workspace_image_id.WorkspaceImageId"
        ] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        description: Optional[
            "capo_appstream.types.image_import_description.ImageImportDescription"
        ] = None,
        display_name: Optional[
            "capo_appstream.types.image_import_display_name.ImageImportDisplayName"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        runtime_validation_config: Optional[
            "capo_appstream.types.runtime_validation_config.RuntimeValidationConfig"
        ] = None,
        agent_software_version: Optional[
            "capo_appstream.types.agent_software_version.AgentSoftwareVersion"
        ] = None,
        app_catalog_config: Optional[
            "capo_appstream.types.app_catalog_config.AppCatalogConfig"
        ] = None,
        dry_run: Optional["capo_appstream.types.boolean.Boolean"] = None,
    ) -> "capo_appstream.types.create_imported_image_result.CreateImportedImageResult":
        """<p>Creates a custom WorkSpaces Applications image by importing an EC2 AMI. This allows you to use your own customized AMI to create WorkSpaces Applications images that support additional instance types beyond the standard stream.* instances.</p>

        Args:
            name (str, optional): <p>A unique name for the imported image. The name must be between 1 and 100 characters and can contain letters, numbers, underscores, periods, and hyphens.</p>
            source_ami_id (str, optional): <p>The ID of the EC2 AMI to import.</p>
            workspace_image_id (str, optional): <p>The ID of the Workspaces Image to import.</p>
            iam_role_arn (str, optional): <p>The ARN of the IAM role that allows WorkSpaces Applications to access your AMI. The role must have permissions to modify image attributes and describe images, with a trust relationship allowing appstream.amazonaws.com to assume the role.</p>
            description (str, optional): <p>An optional description for the imported image. The description must match approved regex patterns and can be up to 256 characters.</p>
            display_name (str, optional): <p>An optional display name for the imported image. The display name must match approved regex patterns and can be up to 100 characters.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the imported image. Tags help you organize and manage your WorkSpaces Applications resources.</p>
            runtime_validation_config (capo_appstream.types.runtime_validation_config.RuntimeValidationConfig, optional): <p>Configuration for runtime validation of the imported image. When specified, WorkSpaces Applications provisions an instance to test streaming functionality, which helps ensure the image is suitable for use.</p>
            agent_software_version (capo_appstream.types.agent_software_version.AgentSoftwareVersion, optional): <p>The version of the WorkSpaces Applications agent to use for the imported image. Choose CURRENT_LATEST to use the agent version available at the time of import, or ALWAYS_LATEST to automatically update to the latest agent version when new versions are released.</p>
            app_catalog_config (list[capo_appstream.types.application_config.ApplicationConfig], optional): <p>Configuration for the application catalog of the imported image. This allows you to specify applications available for streaming, including their paths, icons, and launch parameters. This field contains sensitive data.</p>
            dry_run (bool, optional): <p>When set to true, performs validation checks without actually creating the imported image. Use this to verify your configuration before executing the actual import operation.</p>

        Raises:
            capo_appstream.errors.dry_run_operation_exception.DryRunOperationException: <p>The exception that is thrown when a dry run operation is requested. This indicates that the validation checks have been performed successfully, but no actual resources were created or modified.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_imported_image_request.CreateImportedImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_imported_image_result.CreateImportedImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_imported_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_imported_image.async_create_imported_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_imported_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_imported_image.async_create_imported_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.create_imported_image_request.CreateImportedImageRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_imported_image_request

            return capo_appstream.types.create_imported_image_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateImportedImage", redact_input=_redact_input),
        )
        input_: capo_appstream.types.create_imported_image_request.CreateImportedImageRequest = {}
        if name is not None:
            input_["name"] = name
        if source_ami_id is not None:
            input_["source_ami_id"] = source_ami_id
        if workspace_image_id is not None:
            input_["workspace_image_id"] = workspace_image_id
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if tags is not None:
            input_["tags"] = tags
        if runtime_validation_config is not None:
            input_["runtime_validation_config"] = runtime_validation_config
        if agent_software_version is not None:
            input_["agent_software_version"] = agent_software_version
        if app_catalog_config is not None:
            input_["app_catalog_config"] = app_catalog_config
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        storage_connectors: Optional[
            "capo_appstream.types.storage_connector_list.StorageConnectorList"
        ] = None,
        redirect_url: Optional["capo_appstream.types.redirect_url.RedirectURL"] = None,
        feedback_url: Optional["capo_appstream.types.feedback_url.FeedbackURL"] = None,
        user_settings: Optional[
            "capo_appstream.types.user_setting_list.UserSettingList"
        ] = None,
        application_settings: Optional[
            "capo_appstream.types.application_settings.ApplicationSettings"
        ] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
        access_endpoints: Optional[
            "capo_appstream.types.access_endpoint_list.AccessEndpointList"
        ] = None,
        embed_host_domains: Optional[
            "capo_appstream.types.embed_host_domains.EmbedHostDomains"
        ] = None,
        streaming_experience_settings: Optional[
            "capo_appstream.types.streaming_experience_settings.StreamingExperienceSettings"
        ] = None,
        content_redirection: Optional[
            "capo_appstream.types.content_redirection.ContentRedirection"
        ] = None,
        web_authn_redirection: Optional[
            "capo_appstream.types.web_authn_redirection.WebAuthnRedirection"
        ] = None,
        agent_access_config: Optional[
            "capo_appstream.types.agent_access_config.AgentAccessConfig"
        ] = None,
        storage_connector_authentication: Optional[
            "capo_appstream.types.storage_connector_authentication.StorageConnectorAuthentication"
        ] = None,
        network_optimizer_configuration: Optional[
            "capo_appstream.types.network_optimizer_configuration.NetworkOptimizerConfiguration"
        ] = None,
    ) -> "capo_appstream.types.create_stack_result.CreateStackResult":
        r"""<p>Creates a stack to start streaming applications to users. A stack consists of an associated fleet, user access policies, and storage configurations. </p>

        Args:
            name (str, optional): <p>The name of the stack.</p>
            description (str, optional): <p>The description to display.</p>
            display_name (str, optional): <p>The stack name to display.</p>
            storage_connectors (list[capo_appstream.types.storage_connector.StorageConnector], optional): <p>The storage connectors to enable.</p>
            redirect_url (str, optional): <p>The URL that users are redirected to after their streaming session ends.</p>
            feedback_url (str, optional): <p>The URL that users are redirected to after they click the Send Feedback link. If no URL is specified, no Send Feedback link is displayed.</p>
            user_settings (list[capo_appstream.types.user_setting.UserSetting], optional): <p>The actions that are enabled or disabled for users during their streaming sessions. By default, these actions are enabled. </p>
            application_settings (capo_appstream.types.application_settings.ApplicationSettings, optional): <p>The persistent application settings for users of a stack. When these settings are enabled, changes that users make to applications and Windows settings are automatically saved after each session and applied to the next session.</p>
            tags (dict[str, str], optional): <p>The tags to associate with the stack. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            access_endpoints (list[capo_appstream.types.access_endpoint.AccessEndpoint], optional): <p>The list of interface VPC endpoint (interface endpoint) objects. Users of the stack can connect to WorkSpaces Applications only through the specified endpoints.</p>
            embed_host_domains (list[str], optional): <p>The domains where WorkSpaces Applications streaming sessions can be embedded in an iframe. You must approve the domains that you want to host embedded WorkSpaces Applications streaming sessions. </p>
            streaming_experience_settings (capo_appstream.types.streaming_experience_settings.StreamingExperienceSettings, optional): <p>The streaming protocol you want your stack to prefer. This can be UDP or TCP. Currently, UDP is only supported in the Windows native client.</p>
            content_redirection (capo_appstream.types.content_redirection.ContentRedirection, optional): <p>Configuration for bidirectional URL redirection between the streaming session and the local client. Use HostToClient to redirect URLs from the remote desktop to the local browser.</p>
            web_authn_redirection (capo_appstream.types.web_authn_redirection.WebAuthnRedirection, optional): <p>Configuration for WebAuthn redirection between the streaming session and the user's local device. Use ProcessCompatibilityList to specify which processes can use WebAuthn redirection on Windows fleets.</p>
            agent_access_config (capo_appstream.types.agent_access_config.AgentAccessConfig, optional): <p>The configuration for agent access on the stack. If specified, agent access is enabled for the stack.</p>
            storage_connector_authentication (capo_appstream.types.storage_connector_authentication.StorageConnectorAuthentication, optional): <p>Specifies whether users' cloud storage authentication persists across streaming sessions. When you specify FORCE_REAUTHENTICATION, WorkSpaces Applications removes the stored authentication for the stack's OneDrive and Google Drive connectors when a user's session ends. The user links their cloud storage again on their next session. The default is REUSE_CREDENTIALS.</p>
            network_optimizer_configuration (capo_appstream.types.network_optimizer_configuration.NetworkOptimizerConfiguration, optional): <p>The network optimization configuration for the stack. If you omit this parameter, the AWS default applies. The AWS default is currently disabled.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_stack_request.CreateStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_stack_result.CreateStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_stack.async_create_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_stack.async_create_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateStack")
        )
        input_: capo_appstream.types.create_stack_request.CreateStackRequest = {}
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if storage_connectors is not None:
            input_["storage_connectors"] = storage_connectors
        if redirect_url is not None:
            input_["redirect_url"] = redirect_url
        if feedback_url is not None:
            input_["feedback_url"] = feedback_url
        if user_settings is not None:
            input_["user_settings"] = user_settings
        if application_settings is not None:
            input_["application_settings"] = application_settings
        if tags is not None:
            input_["tags"] = tags
        if access_endpoints is not None:
            input_["access_endpoints"] = access_endpoints
        if embed_host_domains is not None:
            input_["embed_host_domains"] = embed_host_domains
        if streaming_experience_settings is not None:
            input_["streaming_experience_settings"] = streaming_experience_settings
        if content_redirection is not None:
            input_["content_redirection"] = content_redirection
        if web_authn_redirection is not None:
            input_["web_authn_redirection"] = web_authn_redirection
        if agent_access_config is not None:
            input_["agent_access_config"] = agent_access_config
        if storage_connector_authentication is not None:
            input_["storage_connector_authentication"] = (
                storage_connector_authentication
            )
        if network_optimizer_configuration is not None:
            input_["network_optimizer_configuration"] = network_optimizer_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_streaming_url(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.string.String"] = None,
        fleet_name: Optional["capo_appstream.types.string.String"] = None,
        user_id: Optional[
            "capo_appstream.types.streaming_url_user_id.StreamingUrlUserId"
        ] = None,
        application_id: Optional["capo_appstream.types.string.String"] = None,
        validity: Optional["capo_appstream.types.long.Long"] = None,
        session_context: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.create_streaming_url_result.CreateStreamingURLResult":
        """<p>Creates a temporary URL to start an WorkSpaces Applications streaming session for the specified user. A streaming URL enables application streaming to be tested without user setup. </p>

        Args:
            stack_name (str, optional): <p>The name of the stack.</p>
            fleet_name (str, optional): <p>The name of the fleet.</p>
            user_id (str, optional): <p>The identifier of the user.</p>
            application_id (str, optional): <p>The name of the application to launch after the session starts. This is the name that you specified as <b>Name</b> in the Image Assistant. If your fleet is enabled for the <b>Desktop</b> stream view, you can also choose to launch directly to the operating system desktop. To do so, specify <b>Desktop</b>.</p>
            validity (int, optional): <p>The time that the streaming URL will be valid, in seconds. Specify a value between 1 and 604800 seconds. The default is 60 seconds.</p>
            session_context (str, optional): <p>The session context. For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/managing-stacks-fleets.html#managing-stacks-fleets-parameters">Session Context</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_streaming_url_request.CreateStreamingURLRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_streaming_url_result.CreateStreamingURLResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_streaming_url.async_create_streaming_url(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_streaming_url

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_streaming_url.async_create_streaming_url(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appstream.types.create_streaming_url_result.CreateStreamingURLResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_streaming_url_result

            return capo_appstream.types.create_streaming_url_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateStreamingURL", redact_output=_redact_output),
        )
        input_: capo_appstream.types.create_streaming_url_request.CreateStreamingURLRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if user_id is not None:
            input_["user_id"] = user_id
        if application_id is not None:
            input_["application_id"] = application_id
        if validity is not None:
            input_["validity"] = validity
        if session_context is not None:
            input_["session_context"] = session_context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_theme_for_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        footer_links: Optional[
            "capo_appstream.types.theme_footer_links.ThemeFooterLinks"
        ] = None,
        title_text: Optional[
            "capo_appstream.types.theme_title_text.ThemeTitleText"
        ] = None,
        theme_styling: Optional[
            "capo_appstream.types.theme_styling.ThemeStyling"
        ] = None,
        organization_logo_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        favicon_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
    ) -> "capo_appstream.types.create_theme_for_stack_result.CreateThemeForStackResult":
        """<p>Creates custom branding that customizes the appearance of the streaming application catalog page.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack for the theme.</p>
            footer_links (list[capo_appstream.types.theme_footer_link.ThemeFooterLink], optional): <p>The links that are displayed in the footer of the streaming application catalog page. These links are helpful resources for users, such as the organization's IT support and product marketing sites.</p>
            title_text (str, optional): <p>The title that is displayed at the top of the browser tab during users' application streaming sessions.</p>
            theme_styling (capo_appstream.types.theme_styling.ThemeStyling, optional): <p>The color theme that is applied to website links, text, and buttons. These colors are also applied as accents in the background for the streaming application catalog page.</p>
            organization_logo_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The organization logo that appears on the streaming application catalog page.</p>
            favicon_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The S3 location of the favicon. The favicon enables users to recognize their application streaming site in a browser full of tabs or bookmarks. It is displayed at the top of the browser tab for the application streaming site during users' streaming sessions.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_theme_for_stack_request.CreateThemeForStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_theme_for_stack_result.CreateThemeForStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_theme_for_stack.async_create_theme_for_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_theme_for_stack.async_create_theme_for_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateThemeForStack")
        )
        input_: capo_appstream.types.create_theme_for_stack_request.CreateThemeForStackRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if footer_links is not None:
            input_["footer_links"] = footer_links
        if title_text is not None:
            input_["title_text"] = title_text
        if theme_styling is not None:
            input_["theme_styling"] = theme_styling
        if organization_logo_s3_location is not None:
            input_["organization_logo_s3_location"] = organization_logo_s3_location
        if favicon_s3_location is not None:
            input_["favicon_s3_location"] = favicon_s3_location

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_updated_image(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        existing_image_name: Optional["capo_appstream.types.name.Name"] = None,
        new_image_name: Optional["capo_appstream.types.name.Name"] = None,
        new_image_description: Optional[
            "capo_appstream.types.description.Description"
        ] = None,
        new_image_display_name: Optional[
            "capo_appstream.types.display_name.DisplayName"
        ] = None,
        new_image_tags: Optional["capo_appstream.types.tags.Tags"] = None,
        dry_run: Optional["capo_appstream.types.boolean.Boolean"] = None,
    ) -> "capo_appstream.types.create_updated_image_result.CreateUpdatedImageResult":
        r"""<p>Creates a new image with the latest Windows operating system updates, driver updates, and WorkSpaces Applications agent software.</p> <p>For more information, see the "Update an Image by Using Managed WorkSpaces Applications Image Updates" section in <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/administer-images.html">Administer Your WorkSpaces Applications Images</a>, in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>

        Args:
            existing_image_name (str, optional): <p>The name of the image to update.</p>
            new_image_name (str, optional): <p>The name of the new image. The name must be unique within the AWS account and Region.</p>
            new_image_description (str, optional): <p>The description to display for the new image.</p>
            new_image_display_name (str, optional): <p>The name to display for the new image.</p>
            new_image_tags (dict[str, str], optional): <p>The tags to associate with the new image. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            dry_run (bool, optional): <p>Indicates whether to display the status of image update availability before WorkSpaces Applications initiates the process of creating a new updated image. If this value is set to <code>true</code>, WorkSpaces Applications displays whether image updates are available. If this value is set to <code>false</code>, WorkSpaces Applications initiates the process of creating a new updated image without displaying whether image updates are available.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_updated_image_request.CreateUpdatedImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_updated_image_result.CreateUpdatedImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_updated_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_updated_image.async_create_updated_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_updated_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_updated_image.async_create_updated_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUpdatedImage")
        )
        input_: capo_appstream.types.create_updated_image_request.CreateUpdatedImageRequest = {}
        if existing_image_name is not None:
            input_["existing_image_name"] = existing_image_name
        if new_image_name is not None:
            input_["new_image_name"] = new_image_name
        if new_image_description is not None:
            input_["new_image_description"] = new_image_description
        if new_image_display_name is not None:
            input_["new_image_display_name"] = new_image_display_name
        if new_image_tags is not None:
            input_["new_image_tags"] = new_image_tags
        if dry_run is not None:
            input_["dry_run"] = dry_run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_usage_report_subscription(
        self, *, config_overrides: Optional[AsyncAppStreamClientConfig] = None
    ) -> "capo_appstream.types.create_usage_report_subscription_result.CreateUsageReportSubscriptionResult":
        """<p>Creates a usage report subscription. Usage reports are generated daily.</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_usage_report_subscription_request.CreateUsageReportSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_usage_report_subscription_result.CreateUsageReportSubscriptionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_usage_report_subscription

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_usage_report_subscription.async_create_usage_report_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_usage_report_subscription

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_usage_report_subscription.async_create_usage_report_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUsageReportSubscription")
        )
        input_: capo_appstream.types.create_usage_report_subscription_request.CreateUsageReportSubscriptionRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_user(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_name: Optional["capo_appstream.types.username.Username"] = None,
        message_action: Optional[
            "capo_appstream.types.message_action.MessageAction"
        ] = None,
        first_name: Optional[
            "capo_appstream.types.user_attribute_value.UserAttributeValue"
        ] = None,
        last_name: Optional[
            "capo_appstream.types.user_attribute_value.UserAttributeValue"
        ] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
    ) -> "capo_appstream.types.create_user_result.CreateUserResult":
        """<p>Creates a new user in the user pool.</p>

        Args:
            user_name (str, optional): <p>The email address of the user.</p> <note> <p>Users' email addresses are case-sensitive. During login, if they specify an email address that doesn't use the same capitalization as the email address specified when their user pool account was created, a "user does not exist" error message displays.</p> </note>
            message_action (capo_appstream.types.message_action.MessageAction, optional): <p>The action to take for the welcome email that is sent to a user after the user is created in the user pool. If you specify SUPPRESS, no email is sent. If you specify RESEND, do not specify the first name or last name of the user. If the value is null, the email is sent. </p> <note> <p>The temporary password in the welcome email is valid for only 7 days. If users don’t set their passwords within 7 days, you must send them a new welcome email.</p> </note>
            first_name (str, optional): <p>The first name, or given name, of the user.</p>
            last_name (str, optional): <p>The last name, or surname, of the user.</p>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the user. You must specify USERPOOL. </p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_already_exists_exception.ResourceAlreadyExistsException: <p>The specified resource already exists.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.create_user_request.CreateUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.create_user_result.CreateUserResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.create_user.async_create_user(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.create_user.async_create_user(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.create_user_request.CreateUserRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.create_user_request

            return capo_appstream.types.create_user_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateUser", redact_input=_redact_input)
        )
        input_: capo_appstream.types.create_user_request.CreateUserRequest = {}
        if user_name is not None:
            input_["user_name"] = user_name
        if message_action is not None:
            input_["message_action"] = message_action
        if first_name is not None:
            input_["first_name"] = first_name
        if last_name is not None:
            input_["last_name"] = last_name
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_app_block(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_app_block_result.DeleteAppBlockResult":
        """<p>Deletes an app block.</p>

        Args:
            name (str, optional): <p>The name of the app block.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_app_block_request.DeleteAppBlockRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_app_block_result.DeleteAppBlockResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_app_block.async_delete_app_block(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_app_block.async_delete_app_block(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAppBlock")
        )
        input_: capo_appstream.types.delete_app_block_request.DeleteAppBlockRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_app_block_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_app_block_builder_result.DeleteAppBlockBuilderResult":
        """<p>Deletes an app block builder.</p> <p>An app block builder can only be deleted when it has no association with an app block.</p>

        Args:
            name (str, optional): <p>The name of the app block builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_app_block_builder_request.DeleteAppBlockBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_app_block_builder_result.DeleteAppBlockBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_app_block_builder.async_delete_app_block_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_app_block_builder.async_delete_app_block_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAppBlockBuilder")
        )
        input_: capo_appstream.types.delete_app_block_builder_request.DeleteAppBlockBuilderRequest = {}
        if name is not None:
            input_["name"] = name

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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_application_result.DeleteApplicationResult":
        """<p>Deletes an application.</p>

        Args:
            name (str, optional): <p>The name of the application.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_application_request.DeleteApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_application_result.DeleteApplicationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_application.async_delete_application(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_application.async_delete_application(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApplication")
        )
        input_: capo_appstream.types.delete_application_request.DeleteApplicationRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_directory_config(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        directory_name: Optional[
            "capo_appstream.types.directory_name.DirectoryName"
        ] = None,
    ) -> "capo_appstream.types.delete_directory_config_result.DeleteDirectoryConfigResult":
        """<p>Deletes the specified Directory Config object from WorkSpaces Applications. This object includes the information required to join streaming instances to an Active Directory domain.</p>

        Args:
            directory_name (str, optional): <p>The name of the directory configuration.</p>

        Raises:
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_directory_config_request.DeleteDirectoryConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_directory_config_result.DeleteDirectoryConfigResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_directory_config.async_delete_directory_config(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_directory_config.async_delete_directory_config(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDirectoryConfig")
        )
        input_: capo_appstream.types.delete_directory_config_request.DeleteDirectoryConfigRequest = {}
        if directory_name is not None:
            input_["directory_name"] = directory_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_entitlement(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_entitlement_result.DeleteEntitlementResult":
        """<p>Deletes the specified entitlement.</p>

        Args:
            name (str, optional): <p>The name of the entitlement.</p>
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_entitlement_request.DeleteEntitlementRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_entitlement_result.DeleteEntitlementResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_entitlement.async_delete_entitlement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_entitlement.async_delete_entitlement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEntitlement")
        )
        input_: capo_appstream.types.delete_entitlement_request.DeleteEntitlementRequest = {}
        if name is not None:
            input_["name"] = name
        if stack_name is not None:
            input_["stack_name"] = stack_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.delete_fleet_result.DeleteFleetResult":
        """<p>Deletes the specified fleet.</p>

        Args:
            name (str, optional): <p>The name of the fleet.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_fleet_request.DeleteFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_fleet_result.DeleteFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_fleet.async_delete_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_fleet.async_delete_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFleet")
        )
        input_: capo_appstream.types.delete_fleet_request.DeleteFleetRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_image(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_image_result.DeleteImageResult":
        """<p>Deletes the specified image. You cannot delete an image when it is in use. After you delete an image, you cannot provision new capacity using the image.</p>

        Args:
            name (str, optional): <p>The name of the image.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_image_request.DeleteImageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_image_result.DeleteImageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image.async_delete_image(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image.async_delete_image(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteImage")
        )
        input_: capo_appstream.types.delete_image_request.DeleteImageRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_image_builder_result.DeleteImageBuilderResult":
        """<p>Deletes the specified image builder and releases the capacity.</p>

        Args:
            name (str, optional): <p>The name of the image builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_image_builder_request.DeleteImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_image_builder_result.DeleteImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image_builder.async_delete_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image_builder.async_delete_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteImageBuilder")
        )
        input_: capo_appstream.types.delete_image_builder_request.DeleteImageBuilderRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_image_permissions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        shared_account_id: Optional[
            "capo_appstream.types.aws_account_id.AwsAccountId"
        ] = None,
    ) -> "capo_appstream.types.delete_image_permissions_result.DeleteImagePermissionsResult":
        """<p>Deletes permissions for the specified private image. After you delete permissions for an image, AWS accounts to which you previously granted these permissions can no longer use the image.</p>

        Args:
            name (str, optional): <p>The name of the private image.</p>
            shared_account_id (str, optional): <p>The 12-digit identifier of the AWS account for which to delete image permissions.</p>

        Raises:
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_image_permissions_request.DeleteImagePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_image_permissions_result.DeleteImagePermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_image_permissions.async_delete_image_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_image_permissions.async_delete_image_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteImagePermissions")
        )
        input_: capo_appstream.types.delete_image_permissions_request.DeleteImagePermissionsRequest = {}
        if name is not None:
            input_["name"] = name
        if shared_account_id is not None:
            input_["shared_account_id"] = shared_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.delete_stack_result.DeleteStackResult":
        """<p>Deletes the specified stack. After the stack is deleted, the application streaming environment provided by the stack is no longer available to users. Also, any reservations made for application streaming sessions for the stack are released.</p>

        Args:
            name (str, optional): <p>The name of the stack.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_stack_request.DeleteStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_stack_result.DeleteStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_stack.async_delete_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_stack.async_delete_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteStack")
        )
        input_: capo_appstream.types.delete_stack_request.DeleteStackRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_theme_for_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.delete_theme_for_stack_result.DeleteThemeForStackResult":
        """<p>Deletes custom branding that customizes the appearance of the streaming application catalog page.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack for the theme.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_theme_for_stack_request.DeleteThemeForStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_theme_for_stack_result.DeleteThemeForStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_theme_for_stack.async_delete_theme_for_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_theme_for_stack.async_delete_theme_for_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteThemeForStack")
        )
        input_: capo_appstream.types.delete_theme_for_stack_request.DeleteThemeForStackRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_usage_report_subscription(
        self, *, config_overrides: Optional[AsyncAppStreamClientConfig] = None
    ) -> "capo_appstream.types.delete_usage_report_subscription_result.DeleteUsageReportSubscriptionResult":
        """<p>Disables usage report generation.</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_usage_report_subscription_request.DeleteUsageReportSubscriptionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_usage_report_subscription_result.DeleteUsageReportSubscriptionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_usage_report_subscription

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_usage_report_subscription.async_delete_usage_report_subscription(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_usage_report_subscription

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_usage_report_subscription.async_delete_usage_report_subscription(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteUsageReportSubscription")
        )
        input_: capo_appstream.types.delete_usage_report_subscription_request.DeleteUsageReportSubscriptionRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_user(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_name: Optional["capo_appstream.types.username.Username"] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
    ) -> "capo_appstream.types.delete_user_result.DeleteUserResult":
        """<p>Deletes a user from the user pool.</p>

        Args:
            user_name (str, optional): <p>The email address of the user.</p> <note> <p>Users' email addresses are case-sensitive.</p> </note>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the user. You must specify USERPOOL.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.delete_user_request.DeleteUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.delete_user_result.DeleteUserResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.delete_user.async_delete_user(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.delete_user.async_delete_user(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.delete_user_request.DeleteUserRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.delete_user_request

            return capo_appstream.types.delete_user_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteUser", redact_input=_redact_input)
        )
        input_: capo_appstream.types.delete_user_request.DeleteUserRequest = {}
        if user_name is not None:
            input_["user_name"] = user_name
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_app_block_builder_app_block_associations(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        app_block_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_app_block_builder_app_block_associations_result.DescribeAppBlockBuilderAppBlockAssociationsResult":
        """<p>Retrieves a list that describes one or more app block builder associations.</p>

        Args:
            app_block_arn (str, optional): <p>The ARN of the app block.</p>
            app_block_builder_name (str, optional): <p>The name of the app block builder.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_app_block_builder_app_block_associations_request.DescribeAppBlockBuilderAppBlockAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_app_block_builder_app_block_associations_result.DescribeAppBlockBuilderAppBlockAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_block_builder_app_block_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_block_builder_app_block_associations.async_describe_app_block_builder_app_block_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_block_builder_app_block_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_block_builder_app_block_associations.async_describe_app_block_builder_app_block_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeAppBlockBuilderAppBlockAssociations"),
        )
        input_: capo_appstream.types.describe_app_block_builder_app_block_associations_request.DescribeAppBlockBuilderAppBlockAssociationsRequest = {}
        if app_block_arn is not None:
            input_["app_block_arn"] = app_block_arn
        if app_block_builder_name is not None:
            input_["app_block_builder_name"] = app_block_builder_name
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

    async def iter_describe_app_block_builder_app_block_associations(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        app_block_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "AsyncIterator[capo_appstream.types.describe_app_block_builder_app_block_associations_result.DescribeAppBlockBuilderAppBlockAssociationsResult]":
        _token = next_token
        while True:
            _response = await self.describe_app_block_builder_app_block_associations(
                config_overrides=config_overrides,
                app_block_arn=app_block_arn,
                app_block_builder_name=app_block_builder_name,
                max_results=max_results,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_app_block_builders(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "capo_appstream.types.describe_app_block_builders_result.DescribeAppBlockBuildersResult":
        """<p>Retrieves a list that describes one or more app block builders.</p>

        Args:
            names (list[str], optional): <p>The names of the app block builders.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>
            max_results (int, optional): <p>The maximum size of each page of results. The maximum value is 25.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_app_block_builders_request.DescribeAppBlockBuildersRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_app_block_builders_result.DescribeAppBlockBuildersResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_block_builders

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_block_builders.async_describe_app_block_builders(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_block_builders

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_block_builders.async_describe_app_block_builders(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAppBlockBuilders")
        )
        input_: capo_appstream.types.describe_app_block_builders_request.DescribeAppBlockBuildersRequest = {}
        if names is not None:
            input_["names"] = names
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

    async def iter_describe_app_block_builders(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "AsyncIterator[capo_appstream.types.describe_app_block_builders_result.DescribeAppBlockBuildersResult]":
        _token = next_token
        while True:
            _response = await self.describe_app_block_builders(
                config_overrides=config_overrides,
                names=names,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_app_blocks(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        arns: Optional["capo_appstream.types.arn_list.ArnList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "capo_appstream.types.describe_app_blocks_result.DescribeAppBlocksResult":
        """<p>Retrieves a list that describes one or more app blocks.</p>

        Args:
            arns (list[str], optional): <p>The ARNs of the app blocks.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_app_blocks_request.DescribeAppBlocksRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_app_blocks_result.DescribeAppBlocksResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_blocks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_blocks.async_describe_app_blocks(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_blocks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_blocks.async_describe_app_blocks(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAppBlocks")
        )
        input_: capo_appstream.types.describe_app_blocks_request.DescribeAppBlocksRequest = {}
        if arns is not None:
            input_["arns"] = arns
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

    async def describe_application_fleet_associations(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.name.Name"] = None,
        application_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_application_fleet_associations_result.DescribeApplicationFleetAssociationsResult":
        """<p>Retrieves a list that describes one or more application fleet associations. Either ApplicationArn or FleetName must be specified.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet.</p>
            application_arn (str, optional): <p>The ARN of the application.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_application_fleet_associations_request.DescribeApplicationFleetAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_application_fleet_associations_result.DescribeApplicationFleetAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_application_fleet_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_application_fleet_associations.async_describe_application_fleet_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_application_fleet_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_application_fleet_associations.async_describe_application_fleet_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplicationFleetAssociations")
        )
        input_: capo_appstream.types.describe_application_fleet_associations_request.DescribeApplicationFleetAssociationsRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if application_arn is not None:
            input_["application_arn"] = application_arn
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

    async def describe_applications(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        arns: Optional["capo_appstream.types.arn_list.ArnList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "capo_appstream.types.describe_applications_result.DescribeApplicationsResult":
        """<p>Retrieves a list that describes one or more applications.</p>

        Args:
            arns (list[str], optional): <p>The ARNs for the applications.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_applications_request.DescribeApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_applications_result.DescribeApplicationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_applications

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_applications.async_describe_applications(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_applications

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_applications.async_describe_applications(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeApplications")
        )
        input_: capo_appstream.types.describe_applications_request.DescribeApplicationsRequest = {}
        if arns is not None:
            input_["arns"] = arns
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

    async def describe_app_license_usage(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        billing_period: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_app_license_usage_result.DescribeAppLicenseUsageResult":
        """<p>Retrieves license included application usage information.</p>

        Args:
            billing_period (str, optional): <p>Billing period for the usage record.</p> <p>Specify the value in <i>yyyy-mm</i> format. For example, for August 2025, use <i>2025-08</i>.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>Token for pagination of results.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_app_license_usage_request.DescribeAppLicenseUsageRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_app_license_usage_result.DescribeAppLicenseUsageResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_license_usage

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_app_license_usage.async_describe_app_license_usage(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_license_usage

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_app_license_usage.async_describe_app_license_usage(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeAppLicenseUsage")
        )
        input_: capo_appstream.types.describe_app_license_usage_request.DescribeAppLicenseUsageRequest = {}
        if billing_period is not None:
            input_["billing_period"] = billing_period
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

    async def describe_directory_configs(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        directory_names: Optional[
            "capo_appstream.types.directory_name_list.DirectoryNameList"
        ] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_directory_configs_result.DescribeDirectoryConfigsResult":
        """<p>Retrieves a list that describes one or more specified Directory Config objects for WorkSpaces Applications, if the names for these objects are provided. Otherwise, all Directory Config objects in the account are described. These objects include the configuration information required to join fleets and image builders to Microsoft Active Directory domains. </p> <p>Although the response syntax in this topic includes the account password, this password is not returned in the actual response.</p>

        Args:
            directory_names (list[str], optional): <p>The directory names.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_directory_configs_request.DescribeDirectoryConfigsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_directory_configs_result.DescribeDirectoryConfigsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_directory_configs

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_directory_configs.async_describe_directory_configs(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_directory_configs

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_directory_configs.async_describe_directory_configs(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appstream.types.describe_directory_configs_result.DescribeDirectoryConfigsResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.describe_directory_configs_result

            return capo_appstream.types.describe_directory_configs_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeDirectoryConfigs", redact_output=_redact_output),
        )
        input_: capo_appstream.types.describe_directory_configs_request.DescribeDirectoryConfigsRequest = {}
        if directory_names is not None:
            input_["directory_names"] = directory_names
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

    async def describe_entitlements(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "capo_appstream.types.describe_entitlements_result.DescribeEntitlementsResult":
        """<p>Retrieves a list that describes one of more entitlements.</p>

        Args:
            name (str, optional): <p>The name of the entitlement.</p>
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>

        Raises:
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_entitlements_request.DescribeEntitlementsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_entitlements_result.DescribeEntitlementsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_entitlements

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_entitlements.async_describe_entitlements(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_entitlements

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_entitlements.async_describe_entitlements(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeEntitlements")
        )
        input_: capo_appstream.types.describe_entitlements_request.DescribeEntitlementsRequest = {}
        if name is not None:
            input_["name"] = name
        if stack_name is not None:
            input_["stack_name"] = stack_name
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

    async def describe_fleets(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_fleets_result.DescribeFleetsResult":
        """<p>Retrieves a list that describes one or more specified fleets, if the fleet names are provided. Otherwise, all fleets in the account are described.</p>

        Args:
            names (list[str], optional): <p>The names of the fleets to describe.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_fleets_request.DescribeFleetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_fleets_result.DescribeFleetsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_fleets

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_fleets.async_describe_fleets(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_fleets

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_fleets.async_describe_fleets(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeFleets")
        )
        input_: capo_appstream.types.describe_fleets_request.DescribeFleetsRequest = {}
        if names is not None:
            input_["names"] = names
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def wait_until_fleet_started(
        self,
        *,
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_fleets_result.DescribeFleetsResult":
        """Wait for fleet_started.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            names (list[str], optional): <p>The names of the fleets to describe.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_appstream.types.describe_fleets_result.DescribeFleetsResult | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_fleets(  # noqa: F841
                    config_overrides=config_overrides,
                    names=names,
                    next_token=next_token,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "allStringEquals",
                "RUNNING",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "anyStringEquals",
                "STOPPING",
            ):
                raise WaiterFailedError(
                    "fleet_started",
                    "output Fleets[].State anyStringEquals STOPPING (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "anyStringEquals",
                "STOPPED",
            ):
                raise WaiterFailedError(
                    "fleet_started",
                    "output Fleets[].State anyStringEquals STOPPED (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("fleet_started", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def wait_until_fleet_stopped(
        self,
        *,
        max_wait_time: float,
        min_delay: float = 30,
        max_delay: float = 120,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_fleets_result.DescribeFleetsResult":
        """Wait for fleet_stopped.

        Args:
            max_wait_time (float): Maximum total seconds to wait before raising WaiterTimeoutError.
            min_delay (float, optional): Minimum seconds between operation attempts (spec default 2).
            max_delay (float, optional): Maximum seconds between operation attempts (spec default 120).
            names (list[str], optional): <p>The names of the fleets to describe.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
        """
        start = time.monotonic()
        attempt = 0
        while True:
            op_output: "capo_appstream.types.describe_fleets_result.DescribeFleetsResult | None" = None
            op_error: ServiceError | None = None
            try:
                op_output = await self.describe_fleets(  # noqa: F841
                    config_overrides=config_overrides,
                    names=names,
                    next_token=next_token,
                )
            except ServiceError as e:
                op_error = e
            if op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "allStringEquals",
                "STOPPED",
            ):
                return op_output
            elif op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "anyStringEquals",
                "STARTING",
            ):
                raise WaiterFailedError(
                    "fleet_stopped",
                    "output Fleets[].State anyStringEquals STARTING (state=failure)",
                )
            elif op_output is not None and path_matches(
                jmespath.search("fleets[].state", op_output),
                "anyStringEquals",
                "RUNNING",
            ):
                raise WaiterFailedError(
                    "fleet_stopped",
                    "output Fleets[].State anyStringEquals RUNNING (state=failure)",
                )
            elif op_error is not None:
                raise op_error

            elapsed = time.monotonic() - start
            remaining = max_wait_time - elapsed
            if remaining <= 0:
                raise WaiterTimeoutError("fleet_stopped", max_wait_time)
            delay = min(max_delay, min_delay * (2**attempt))
            delay = random.uniform(min_delay, delay)
            delay = min(delay, remaining)
            await anysleep(delay)
            attempt += 1

    async def describe_image_builders(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_image_builders_result.DescribeImageBuildersResult":
        """<p>Retrieves a list that describes one or more specified image builders, if the image builder names are provided. Otherwise, all image builders in the account are described.</p> <p>The description of each image builder includes its agent access configuration, if agent access is enabled.</p>

        Args:
            names (list[str], optional): <p>The names of the image builders to describe.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_image_builders_request.DescribeImageBuildersRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_image_builders_result.DescribeImageBuildersResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_image_builders

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_image_builders.async_describe_image_builders(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_image_builders

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_image_builders.async_describe_image_builders(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImageBuilders")
        )
        input_: capo_appstream.types.describe_image_builders_request.DescribeImageBuildersRequest = {}
        if names is not None:
            input_["names"] = names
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

    async def describe_image_permissions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        max_results: Optional["capo_appstream.types.max_results.MaxResults"] = None,
        shared_aws_account_ids: Optional[
            "capo_appstream.types.aws_account_id_list.AwsAccountIdList"
        ] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_image_permissions_result.DescribeImagePermissionsResult":
        """<p>Retrieves a list that describes the permissions for shared AWS account IDs on a private image that you own. </p>

        Args:
            name (str, optional): <p>The name of the private image for which to describe permissions. The image must be one that you own. </p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            shared_aws_account_ids (list[str], optional): <p>The 12-digit identifier of one or more AWS accounts with which the image is shared.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_image_permissions_request.DescribeImagePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_image_permissions_result.DescribeImagePermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_image_permissions.async_describe_image_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_image_permissions.async_describe_image_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImagePermissions")
        )
        input_: capo_appstream.types.describe_image_permissions_request.DescribeImagePermissionsRequest = {}
        if name is not None:
            input_["name"] = name
        if max_results is not None:
            input_["max_results"] = max_results
        if shared_aws_account_ids is not None:
            input_["shared_aws_account_ids"] = shared_aws_account_ids
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_describe_image_permissions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        max_results: Optional["capo_appstream.types.max_results.MaxResults"] = None,
        shared_aws_account_ids: Optional[
            "capo_appstream.types.aws_account_id_list.AwsAccountIdList"
        ] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "AsyncIterator[capo_appstream.types.describe_image_permissions_result.DescribeImagePermissionsResult]":
        _token = next_token
        while True:
            _response = await self.describe_image_permissions(
                config_overrides=config_overrides,
                name=name,
                max_results=max_results,
                shared_aws_account_ids=shared_aws_account_ids,
                next_token=_token,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_images(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        arns: Optional["capo_appstream.types.arn_list.ArnList"] = None,
        type: Optional["capo_appstream.types.visibility_type.VisibilityType"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional[
            "capo_appstream.types.describe_images_max_results.DescribeImagesMaxResults"
        ] = None,
    ) -> "capo_appstream.types.describe_images_result.DescribeImagesResult":
        """<p>Retrieves a list that describes one or more specified images, if the image names or image ARNs are provided. Otherwise, all images in the account are described.</p>

        Args:
            names (list[str], optional): <p>The names of the public or private images to describe.</p>
            arns (list[str], optional): <p>The ARNs of the public, private, and shared images to describe.</p>
            type (capo_appstream.types.visibility_type.VisibilityType, optional): <p>The type of image (public, private, or shared) to describe. </p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_images_request.DescribeImagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_images_result.DescribeImagesResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_images

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_images.async_describe_images(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_images

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_images.async_describe_images(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeImages")
        )
        input_: capo_appstream.types.describe_images_request.DescribeImagesRequest = {}
        if names is not None:
            input_["names"] = names
        if arns is not None:
            input_["arns"] = arns
        if type is not None:
            input_["type"] = type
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

    async def iter_describe_images(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        arns: Optional["capo_appstream.types.arn_list.ArnList"] = None,
        type: Optional["capo_appstream.types.visibility_type.VisibilityType"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional[
            "capo_appstream.types.describe_images_max_results.DescribeImagesMaxResults"
        ] = None,
    ) -> "AsyncIterator[capo_appstream.types.describe_images_result.DescribeImagesResult]":
        _token = next_token
        while True:
            _response = await self.describe_images(
                config_overrides=config_overrides,
                names=names,
                arns=arns,
                type=type,
                next_token=_token,
                max_results=max_results,
            )
            yield _response
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def describe_sessions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        fleet_name: Optional["capo_appstream.types.name.Name"] = None,
        user_id: Optional["capo_appstream.types.user_id.UserId"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        limit: Optional["capo_appstream.types.integer.Integer"] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
        instance_id: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_sessions_result.DescribeSessionsResult":
        """<p>Retrieves a list that describes the streaming sessions for a specified stack and fleet. If a UserId is provided for the stack and fleet, only streaming sessions for that user are described. If an authentication type is not provided, the default is to authenticate users using a streaming URL.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack. This value is case-sensitive.</p>
            fleet_name (str, optional): <p>The name of the fleet. This value is case-sensitive.</p>
            user_id (str, optional): <p>The user identifier (ID). If you specify a user ID, you must also specify the authentication type.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>
            limit (int, optional): <p>The size of each page of results. The default value is 20 and the maximum value is 50.</p>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication method. Specify <code>API</code> for a user authenticated using a streaming URL or <code>SAML</code> for a SAML federated user. The default is to authenticate users using a streaming URL.</p>
            instance_id (str, optional): <p>The identifier for the instance hosting the session.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_sessions_request.DescribeSessionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_sessions_result.DescribeSessionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_sessions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_sessions.async_describe_sessions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_sessions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_sessions.async_describe_sessions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSessions")
        )
        input_: capo_appstream.types.describe_sessions_request.DescribeSessionsRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if user_id is not None:
            input_["user_id"] = user_id
        if next_token is not None:
            input_["next_token"] = next_token
        if limit is not None:
            input_["limit"] = limit
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type
        if instance_id is not None:
            input_["instance_id"] = instance_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_software_associations(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        associated_resource: Optional["capo_appstream.types.arn.Arn"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_software_associations_result.DescribeSoftwareAssociationsResult":
        """<p>Retrieves license included application associations for a specified resource.</p>

        Args:
            associated_resource (str, optional): <p>The ARN of the resource to describe software associations. Possible resources are Image and ImageBuilder.</p>
            max_results (int, optional): <p>The maximum number of results to return.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_software_associations_request.DescribeSoftwareAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_software_associations_result.DescribeSoftwareAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_software_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_software_associations.async_describe_software_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_software_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_software_associations.async_describe_software_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeSoftwareAssociations")
        )
        input_: capo_appstream.types.describe_software_associations_request.DescribeSoftwareAssociationsRequest = {}
        if associated_resource is not None:
            input_["associated_resource"] = associated_resource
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

    async def describe_stacks(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        names: Optional["capo_appstream.types.string_list.StringList"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_stacks_result.DescribeStacksResult":
        """<p>Retrieves a list that describes one or more specified stacks, if the stack names are provided. Otherwise, all stacks in the account are described.</p>

        Args:
            names (list[str], optional): <p>The names of the stacks to describe.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_stacks_request.DescribeStacksRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_stacks_result.DescribeStacksResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_stacks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_stacks.async_describe_stacks(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_stacks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_stacks.async_describe_stacks(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeStacks")
        )
        input_: capo_appstream.types.describe_stacks_request.DescribeStacksRequest = {}
        if names is not None:
            input_["names"] = names
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_theme_for_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.describe_theme_for_stack_result.DescribeThemeForStackResult":
        """<p>Retrieves a list that describes the theme for a specified stack. A theme is custom branding that customizes the appearance of the streaming application catalog page.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack for the theme.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_theme_for_stack_request.DescribeThemeForStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_theme_for_stack_result.DescribeThemeForStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_theme_for_stack.async_describe_theme_for_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_theme_for_stack.async_describe_theme_for_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeThemeForStack")
        )
        input_: capo_appstream.types.describe_theme_for_stack_request.DescribeThemeForStackRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def describe_usage_report_subscriptions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_usage_report_subscriptions_result.DescribeUsageReportSubscriptionsResult":
        """<p>Retrieves a list that describes one or more usage report subscriptions.</p>

        Args:
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_usage_report_subscriptions_request.DescribeUsageReportSubscriptionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_usage_report_subscriptions_result.DescribeUsageReportSubscriptionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_usage_report_subscriptions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_usage_report_subscriptions.async_describe_usage_report_subscriptions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_usage_report_subscriptions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_usage_report_subscriptions.async_describe_usage_report_subscriptions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribeUsageReportSubscriptions")
        )
        input_: capo_appstream.types.describe_usage_report_subscriptions_request.DescribeUsageReportSubscriptionsRequest = {}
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

    async def describe_users(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_users_result.DescribeUsersResult":
        """<p>Retrieves a list that describes one or more specified users in the user pool.</p>

        Args:
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the users in the user pool to describe. You must specify USERPOOL.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_users_request.DescribeUsersRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_users_result.DescribeUsersResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_users

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_users.async_describe_users(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_users

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_users.async_describe_users(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_appstream.types.describe_users_result.DescribeUsersResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.describe_users_result

            return capo_appstream.types.describe_users_result._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DescribeUsers", redact_output=_redact_output),
        )
        input_: capo_appstream.types.describe_users_request.DescribeUsersRequest = {}
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type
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

    async def describe_user_stack_associations(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.string.String"] = None,
        user_name: Optional["capo_appstream.types.username.Username"] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
        max_results: Optional["capo_appstream.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.describe_user_stack_associations_result.DescribeUserStackAssociationsResult":
        """<p>Retrieves a list that describes the UserStackAssociation objects. You must specify either or both of the following:</p> <ul> <li> <p>The stack name</p> </li> <li> <p>The user name (email address of the user associated with the stack) and the authentication type for the user</p> </li> </ul>

        Args:
            stack_name (str, optional): <p>The name of the stack that is associated with the user.</p>
            user_name (str, optional): <p>The email address of the user who is associated with the stack.</p> <note> <p>Users' email addresses are case-sensitive.</p> </note>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the user who is associated with the stack. You must specify USERPOOL.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.describe_user_stack_associations_request.DescribeUserStackAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.describe_user_stack_associations_result.DescribeUserStackAssociationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_user_stack_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.describe_user_stack_associations.async_describe_user_stack_associations(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_user_stack_associations

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.describe_user_stack_associations.async_describe_user_stack_associations(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.describe_user_stack_associations_request.DescribeUserStackAssociationsRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.describe_user_stack_associations_request

            return capo_appstream.types.describe_user_stack_associations_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_appstream.types.describe_user_stack_associations_result.DescribeUserStackAssociationsResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.describe_user_stack_associations_result

            return capo_appstream.types.describe_user_stack_associations_result._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "DescribeUserStackAssociations",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appstream.types.describe_user_stack_associations_request.DescribeUserStackAssociationsRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if user_name is not None:
            input_["user_name"] = user_name
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type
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

    async def disable_user(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_name: Optional["capo_appstream.types.username.Username"] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
    ) -> "capo_appstream.types.disable_user_result.DisableUserResult":
        """<p>Disables the specified user in the user pool. Users can't sign in to WorkSpaces Applications until they are re-enabled. This action does not delete the user. </p>

        Args:
            user_name (str, optional): <p>The email address of the user.</p> <note> <p>Users' email addresses are case-sensitive.</p> </note>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the user. You must specify USERPOOL.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disable_user_request.DisableUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disable_user_result.DisableUserResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disable_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disable_user.async_disable_user(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disable_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disable_user.async_disable_user(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.disable_user_request.DisableUserRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.disable_user_request

            return capo_appstream.types.disable_user_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DisableUser", redact_input=_redact_input),
        )
        input_: capo_appstream.types.disable_user_request.DisableUserRequest = {}
        if user_name is not None:
            input_["user_name"] = user_name
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_app_block_builder_app_block(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        app_block_builder_name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.disassociate_app_block_builder_app_block_result.DisassociateAppBlockBuilderAppBlockResult":
        """<p>Disassociates a specified app block builder from a specified app block.</p>

        Args:
            app_block_arn (str, optional): <p>The ARN of the app block.</p>
            app_block_builder_name (str, optional): <p>The name of the app block builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disassociate_app_block_builder_app_block_request.DisassociateAppBlockBuilderAppBlockRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disassociate_app_block_builder_app_block_result.DisassociateAppBlockBuilderAppBlockResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_app_block_builder_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_app_block_builder_app_block.async_disassociate_app_block_builder_app_block(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_app_block_builder_app_block

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_app_block_builder_app_block.async_disassociate_app_block_builder_app_block(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAppBlockBuilderAppBlock")
        )
        input_: capo_appstream.types.disassociate_app_block_builder_app_block_request.DisassociateAppBlockBuilderAppBlockRequest = {}
        if app_block_arn is not None:
            input_["app_block_arn"] = app_block_arn
        if app_block_builder_name is not None:
            input_["app_block_builder_name"] = app_block_builder_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_application_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.name.Name"] = None,
        application_arn: Optional["capo_appstream.types.arn.Arn"] = None,
    ) -> "capo_appstream.types.disassociate_application_fleet_result.DisassociateApplicationFleetResult":
        """<p>Disassociates the specified application from the fleet.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet.</p>
            application_arn (str, optional): <p>The ARN of the application.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disassociate_application_fleet_request.DisassociateApplicationFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disassociate_application_fleet_result.DisassociateApplicationFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_application_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_application_fleet.async_disassociate_application_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_application_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_application_fleet.async_disassociate_application_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateApplicationFleet")
        )
        input_: capo_appstream.types.disassociate_application_fleet_request.DisassociateApplicationFleetRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if application_arn is not None:
            input_["application_arn"] = application_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_application_from_entitlement(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        entitlement_name: Optional["capo_appstream.types.name.Name"] = None,
        application_identifier: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.disassociate_application_from_entitlement_result.DisassociateApplicationFromEntitlementResult":
        """<p>Deletes the specified application from the specified entitlement.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>
            entitlement_name (str, optional): <p>The name of the entitlement.</p>
            application_identifier (str, optional): <p>The identifier of the application to remove from the entitlement.</p>

        Raises:
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disassociate_application_from_entitlement_request.DisassociateApplicationFromEntitlementRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disassociate_application_from_entitlement_result.DisassociateApplicationFromEntitlementResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_application_from_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_application_from_entitlement.async_disassociate_application_from_entitlement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_application_from_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_application_from_entitlement.async_disassociate_application_from_entitlement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateApplicationFromEntitlement")
        )
        input_: capo_appstream.types.disassociate_application_from_entitlement_request.DisassociateApplicationFromEntitlementRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if entitlement_name is not None:
            input_["entitlement_name"] = entitlement_name
        if application_identifier is not None:
            input_["application_identifier"] = application_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.string.String"] = None,
        stack_name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.disassociate_fleet_result.DisassociateFleetResult":
        """<p>Disassociates the specified fleet from the specified stack.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet.</p>
            stack_name (str, optional): <p>The name of the stack.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disassociate_fleet_request.DisassociateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disassociate_fleet_result.DisassociateFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_fleet.async_disassociate_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_fleet.async_disassociate_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateFleet")
        )
        input_: capo_appstream.types.disassociate_fleet_request.DisassociateFleetRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if stack_name is not None:
            input_["stack_name"] = stack_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_software_from_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        image_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        software_names: Optional["capo_appstream.types.string_list.StringList"] = None,
    ) -> "capo_appstream.types.disassociate_software_from_image_builder_result.DisassociateSoftwareFromImageBuilderResult":
        """<p>Removes license included application(s) association(s) from an image builder instance.</p>

        Args:
            image_builder_name (str, optional): <p>The name of the target image builder instance.</p>
            software_names (list[str], optional): <p>The list of license included applications to disassociate from the image builder.</p> <p>Possible values include the following:</p> <ul> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Professional_Plus_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Professional_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Professional_64Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Office_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2021_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_32Bit</p> </li> <li> <p>Microsoft_Visio_2024_LTSC_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2021_Standard_64Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_32Bit</p> </li> <li> <p>Microsoft_Project_2024_Standard_64Bit</p> </li> </ul>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.disassociate_software_from_image_builder_request.DisassociateSoftwareFromImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.disassociate_software_from_image_builder_result.DisassociateSoftwareFromImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_software_from_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.disassociate_software_from_image_builder.async_disassociate_software_from_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_software_from_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.disassociate_software_from_image_builder.async_disassociate_software_from_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateSoftwareFromImageBuilder")
        )
        input_: capo_appstream.types.disassociate_software_from_image_builder_request.DisassociateSoftwareFromImageBuilderRequest = {}
        if image_builder_name is not None:
            input_["image_builder_name"] = image_builder_name
        if software_names is not None:
            input_["software_names"] = software_names

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def drain_session_instance(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        session_id: Optional["capo_appstream.types.string.String"] = None,
    ) -> (
        "capo_appstream.types.drain_session_instance_result.DrainSessionInstanceResult"
    ):
        """<p>Drains the instance hosting the specified streaming session. The instance stops accepting new sessions while existing sessions continue uninterrupted. Once all sessions end, the instance is reclaimed and replaced. This only applies to multi-session fleets.</p>

        Args:
            session_id (str, optional): <p>The identifier of the streaming session.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.drain_session_instance_request.DrainSessionInstanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.drain_session_instance_result.DrainSessionInstanceResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.drain_session_instance

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.drain_session_instance.async_drain_session_instance(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.drain_session_instance

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.drain_session_instance.async_drain_session_instance(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DrainSessionInstance")
        )
        input_: capo_appstream.types.drain_session_instance_request.DrainSessionInstanceRequest = {}
        if session_id is not None:
            input_["session_id"] = session_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_user(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        user_name: Optional["capo_appstream.types.username.Username"] = None,
        authentication_type: Optional[
            "capo_appstream.types.authentication_type.AuthenticationType"
        ] = None,
    ) -> "capo_appstream.types.enable_user_result.EnableUserResult":
        """<p>Enables a user in the user pool. After being enabled, users can sign in to WorkSpaces Applications and open applications from the stacks to which they are assigned.</p>

        Args:
            user_name (str, optional): <p>The email address of the user.</p> <note> <p>Users' email addresses are case-sensitive. During login, if they specify an email address that doesn't use the same capitalization as the email address specified when their user pool account was created, a "user does not exist" error message displays. </p> </note>
            authentication_type (capo_appstream.types.authentication_type.AuthenticationType, optional): <p>The authentication type for the user. You must specify USERPOOL.</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.enable_user_request.EnableUserRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.enable_user_result.EnableUserResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.enable_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.enable_user.async_enable_user(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.enable_user

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.enable_user.async_enable_user(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.enable_user_request.EnableUserRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.enable_user_request

            return capo_appstream.types.enable_user_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableUser", redact_input=_redact_input)
        )
        input_: capo_appstream.types.enable_user_request.EnableUserRequest = {}
        if user_name is not None:
            input_["user_name"] = user_name
        if authentication_type is not None:
            input_["authentication_type"] = authentication_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def expire_session(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        session_id: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.expire_session_result.ExpireSessionResult":
        """<p>Immediately stops the specified streaming session.</p>

        Args:
            session_id (str, optional): <p>The identifier of the streaming session.</p>

        Raises:
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.expire_session_request.ExpireSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.expire_session_result.ExpireSessionResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.expire_session

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.expire_session.async_expire_session(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.expire_session

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.expire_session.async_expire_session(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ExpireSession")
        )
        input_: capo_appstream.types.expire_session_request.ExpireSessionRequest = {}
        if session_id is not None:
            input_["session_id"] = session_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_export_image_task(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        task_id: Optional["capo_appstream.types.uuid.UUID"] = None,
    ) -> "capo_appstream.types.get_export_image_task_result.GetExportImageTaskResult":
        """<p>Retrieves information about an export image task, including its current state, progress, and any error details.</p>

        Args:
            task_id (str, optional): <p>The unique identifier of the export image task to retrieve information about.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.get_export_image_task_request.GetExportImageTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.get_export_image_task_result.GetExportImageTaskResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.get_export_image_task

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.get_export_image_task.async_get_export_image_task(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.get_export_image_task

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.get_export_image_task.async_get_export_image_task(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetExportImageTask")
        )
        input_: capo_appstream.types.get_export_image_task_request.GetExportImageTaskRequest = {}
        if task_id is not None:
            input_["task_id"] = task_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_associated_fleets(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.string.String"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> (
        "capo_appstream.types.list_associated_fleets_result.ListAssociatedFleetsResult"
    ):
        """<p>Retrieves the name of the fleet that is associated with the specified stack.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.list_associated_fleets_request.ListAssociatedFleetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.list_associated_fleets_result.ListAssociatedFleetsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_associated_fleets

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_associated_fleets.async_list_associated_fleets(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_associated_fleets

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_associated_fleets.async_list_associated_fleets(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedFleets")
        )
        input_: capo_appstream.types.list_associated_fleets_request.ListAssociatedFleetsRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_associated_stacks(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        fleet_name: Optional["capo_appstream.types.string.String"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> (
        "capo_appstream.types.list_associated_stacks_result.ListAssociatedStacksResult"
    ):
        """<p>Retrieves the name of the stack with which the specified fleet is associated.</p>

        Args:
            fleet_name (str, optional): <p>The name of the fleet.</p>
            next_token (str, optional): <p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>

        Raises:
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.list_associated_stacks_request.ListAssociatedStacksRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.list_associated_stacks_result.ListAssociatedStacksResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_associated_stacks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_associated_stacks.async_list_associated_stacks(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_associated_stacks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_associated_stacks.async_list_associated_stacks(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssociatedStacks")
        )
        input_: capo_appstream.types.list_associated_stacks_request.ListAssociatedStacksRequest = {}
        if fleet_name is not None:
            input_["fleet_name"] = fleet_name
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_entitled_applications(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        entitlement_name: Optional["capo_appstream.types.name.Name"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
        max_results: Optional["capo_appstream.types.integer.Integer"] = None,
    ) -> "capo_appstream.types.list_entitled_applications_result.ListEntitledApplicationsResult":
        """<p>Retrieves a list of entitled applications.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>
            entitlement_name (str, optional): <p>The name of the entitlement.</p>
            next_token (str, optional): <p>The pagination token used to retrieve the next page of results for this operation.</p>
            max_results (int, optional): <p>The maximum size of each page of results.</p>

        Raises:
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.list_entitled_applications_request.ListEntitledApplicationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.list_entitled_applications_result.ListEntitledApplicationsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_entitled_applications

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_entitled_applications.async_list_entitled_applications(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_entitled_applications

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_entitled_applications.async_list_entitled_applications(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEntitledApplications")
        )
        input_: capo_appstream.types.list_entitled_applications_request.ListEntitledApplicationsRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if entitlement_name is not None:
            input_["entitlement_name"] = entitlement_name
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

    async def list_export_image_tasks(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        filters: Optional["capo_appstream.types.filters.Filters"] = None,
        max_results: Optional["capo_appstream.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_appstream.types.string.String"] = None,
    ) -> (
        "capo_appstream.types.list_export_image_tasks_result.ListExportImageTasksResult"
    ):
        """<p>Lists export image tasks, with optional filtering and pagination. Use this operation to monitor the status of multiple export operations.</p>

        Args:
            filters (list[capo_appstream.types.filter.Filter], optional): <p>Optional filters to apply when listing export image tasks. Filters help you narrow down the results based on specific criteria.</p>
            max_results (int, optional): <p>The maximum number of export image tasks to return in a single request. The valid range is 1-500, with a default of 50.</p>
            next_token (str, optional): <p>The pagination token from a previous request. Use this to retrieve the next page of results when there are more tasks than the MaxResults limit.</p>

        Raises:
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.list_export_image_tasks_request.ListExportImageTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.list_export_image_tasks_result.ListExportImageTasksResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_export_image_tasks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_export_image_tasks.async_list_export_image_tasks(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_export_image_tasks

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_export_image_tasks.async_list_export_image_tasks(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListExportImageTasks")
        )
        input_: capo_appstream.types.list_export_image_tasks_request.ListExportImageTasksRequest = {}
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

    async def list_tags_for_resource(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        resource_arn: Optional["capo_appstream.types.arn.Arn"] = None,
    ) -> "capo_appstream.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Retrieves a list of all tags for the specified WorkSpaces Applications resource. You can tag WorkSpaces Applications image builders, images, fleets, and stacks.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>

        Args:
            resource_arn (str, optional): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_tags_for_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.list_tags_for_resource.async_list_tags_for_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_appstream.types.list_tags_for_resource_request.ListTagsForResourceRequest = {}
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_app_block_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> (
        "capo_appstream.types.start_app_block_builder_result.StartAppBlockBuilderResult"
    ):
        """<p>Starts an app block builder.</p> <p>An app block builder can only be started when it's associated with an app block.</p> <p>Starting an app block builder starts a new instance, which is equivalent to an elastic fleet instance with application builder assistance functionality.</p>

        Args:
            name (str, optional): <p>The name of the app block builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.start_app_block_builder_request.StartAppBlockBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.start_app_block_builder_result.StartAppBlockBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_app_block_builder.async_start_app_block_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_app_block_builder.async_start_app_block_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAppBlockBuilder")
        )
        input_: capo_appstream.types.start_app_block_builder_request.StartAppBlockBuilderRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.start_fleet_result.StartFleetResult":
        """<p>Starts the specified fleet.</p>

        Args:
            name (str, optional): <p>The name of the fleet.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.start_fleet_request.StartFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.start_fleet_result.StartFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_fleet.async_start_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_fleet.async_start_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartFleet")
        )
        input_: capo_appstream.types.start_fleet_request.StartFleetRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
        appstream_agent_version: Optional[
            "capo_appstream.types.appstream_agent_version.AppstreamAgentVersion"
        ] = None,
    ) -> "capo_appstream.types.start_image_builder_result.StartImageBuilderResult":
        """<p>Starts the specified image builder.</p>

        Args:
            name (str, optional): <p>The name of the image builder.</p>
            appstream_agent_version (str, optional): <p>The version of the WorkSpaces Applications agent to use for this image builder. To use the latest version of the WorkSpaces Applications agent, specify [LATEST]. </p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.start_image_builder_request.StartImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.start_image_builder_result.StartImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_image_builder.async_start_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_image_builder.async_start_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartImageBuilder")
        )
        input_: capo_appstream.types.start_image_builder_request.StartImageBuilderRequest = {}
        if name is not None:
            input_["name"] = name
        if appstream_agent_version is not None:
            input_["appstream_agent_version"] = appstream_agent_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_software_deployment_to_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        image_builder_name: Optional["capo_appstream.types.name.Name"] = None,
        retry_failed_deployments: Optional[
            "capo_appstream.types.boolean.Boolean"
        ] = None,
    ) -> "capo_appstream.types.start_software_deployment_to_image_builder_result.StartSoftwareDeploymentToImageBuilderResult":
        """<p>Initiates license included applications deployment to an image builder instance.</p>

        Args:
            image_builder_name (str, optional): <p>The name of the target image builder instance.</p>
            retry_failed_deployments (bool, optional): <p>Whether to retry previously failed license included application deployments.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.start_software_deployment_to_image_builder_request.StartSoftwareDeploymentToImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.start_software_deployment_to_image_builder_result.StartSoftwareDeploymentToImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_software_deployment_to_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.start_software_deployment_to_image_builder.async_start_software_deployment_to_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_software_deployment_to_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.start_software_deployment_to_image_builder.async_start_software_deployment_to_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartSoftwareDeploymentToImageBuilder")
        )
        input_: capo_appstream.types.start_software_deployment_to_image_builder_request.StartSoftwareDeploymentToImageBuilderRequest = {}
        if image_builder_name is not None:
            input_["image_builder_name"] = image_builder_name
        if retry_failed_deployments is not None:
            input_["retry_failed_deployments"] = retry_failed_deployments

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_app_block_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
    ) -> "capo_appstream.types.stop_app_block_builder_result.StopAppBlockBuilderResult":
        """<p>Stops an app block builder.</p> <p>Stopping an app block builder terminates the instance, and the instance state is not persisted.</p>

        Args:
            name (str, optional): <p>The name of the app block builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.stop_app_block_builder_request.StopAppBlockBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.stop_app_block_builder_result.StopAppBlockBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_app_block_builder.async_stop_app_block_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_app_block_builder.async_stop_app_block_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopAppBlockBuilder")
        )
        input_: capo_appstream.types.stop_app_block_builder_request.StopAppBlockBuilderRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.stop_fleet_result.StopFleetResult":
        """<p>Stops the specified fleet.</p>

        Args:
            name (str, optional): <p>The name of the fleet.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.stop_fleet_request.StopFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.stop_fleet_result.StopFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_fleet.async_stop_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_fleet.async_stop_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopFleet")
        )
        input_: capo_appstream.types.stop_fleet_request.StopFleetRequest = {}
        if name is not None:
            input_["name"] = name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
    ) -> "capo_appstream.types.stop_image_builder_result.StopImageBuilderResult":
        """<p>Stops the specified image builder.</p>

        Args:
            name (str, optional): <p>The name of the image builder.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.stop_image_builder_request.StopImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.stop_image_builder_result.StopImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.stop_image_builder.async_stop_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.stop_image_builder.async_stop_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopImageBuilder")
        )
        input_: capo_appstream.types.stop_image_builder_request.StopImageBuilderRequest = {}
        if name is not None:
            input_["name"] = name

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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        resource_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        tags: Optional["capo_appstream.types.tags.Tags"] = None,
    ) -> "capo_appstream.types.tag_resource_response.TagResourceResponse":
        r"""<p>Adds or overwrites one or more tags for the specified WorkSpaces Applications resource. You can tag WorkSpaces Applications image builders, images, fleets, and stacks.</p> <p>Each tag consists of a key and an optional value. If a resource already has a tag with the same key, this operation updates its value.</p> <p>To list the current tags for your resources, use <a>ListTagsForResource</a>. To disassociate tags from your resources, use <a>UntagResource</a>.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>

        Args:
            resource_arn (str, optional): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tags (dict[str, str], optional): <p>The tags to associate. A tag is a key-value pair, and the value is optional. For example, Environment=Test. If you do not specify a value, Environment=. </p> <p>If you do not specify a value, the value is set to an empty string.</p> <p>Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following special characters: </p> <p>_ . : / = + \ - @</p>

        Raises:
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.tag_resource_response.TagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.tag_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.tag_resource.async_tag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_appstream.types.tag_resource_request.TagResourceRequest = {}
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if tags is not None:
            input_["tags"] = tags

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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        resource_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        tag_keys: Optional["capo_appstream.types.tag_key_list.TagKeyList"] = None,
    ) -> "capo_appstream.types.untag_resource_response.UntagResourceResponse":
        """<p>Disassociates one or more specified tags from the specified WorkSpaces Applications resource.</p> <p>To list the current tags for your resources, use <a>ListTagsForResource</a>.</p> <p>For more information about tags, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/tagging-basic.html">Tagging Your Resources</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>

        Args:
            resource_arn (str, optional): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tag_keys (list[str], optional): <p>The tag keys for the tags to disassociate.</p>

        Raises:
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.untag_resource_response.UntagResourceResponse"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.untag_resource

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.untag_resource.async_untag_resource(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_appstream.types.untag_resource_request.UntagResourceRequest = {}
        if resource_arn is not None:
            input_["resource_arn"] = resource_arn
        if tag_keys is not None:
            input_["tag_keys"] = tag_keys

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_app_block_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        platform: Optional["capo_appstream.types.platform_type.PlatformType"] = None,
        instance_type: Optional["capo_appstream.types.string.String"] = None,
        vpc_config: Optional["capo_appstream.types.vpc_config.VpcConfig"] = None,
        enable_default_internet_access: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        access_endpoints: Optional[
            "capo_appstream.types.access_endpoint_list.AccessEndpointList"
        ] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.app_block_builder_attributes.AppBlockBuilderAttributes"
        ] = None,
        disable_imdsv1: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
    ) -> "capo_appstream.types.update_app_block_builder_result.UpdateAppBlockBuilderResult":
        """<p>Updates an app block builder.</p> <p>If the app block builder is in the <code>STARTING</code> or <code>STOPPING</code> state, you can't update it. If the app block builder is in the <code>RUNNING</code> state, you can only update the DisplayName and Description. If the app block builder is in the <code>STOPPED</code> state, you can update any attribute except the Name.</p>

        Args:
            name (str, optional): <p>The unique name for the app block builder.</p>
            description (str, optional): <p>The description of the app block builder.</p>
            display_name (str, optional): <p>The display name of the app block builder.</p>
            platform (capo_appstream.types.platform_type.PlatformType, optional): <p>The platform of the app block builder.</p> <p> <code>WINDOWS_SERVER_2019</code> is the only valid value.</p>
            instance_type (str, optional): <p>The instance type to use when launching the app block builder. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> </ul>
            vpc_config (capo_appstream.types.vpc_config.VpcConfig, optional): <p>The VPC configuration for the app block builder.</p> <p>App block builders require that you specify at least two subnets in different availability zones.</p>
            enable_default_internet_access (bool, optional): <p>Enables or disables default internet access for the app block builder.</p>
            iam_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role to apply to the app block builder. To assume a role, the app block builder calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            access_endpoints (list[capo_appstream.types.access_endpoint.AccessEndpoint], optional): <p>The list of interface VPC endpoint (interface endpoint) objects. Administrators can connect to the app block builder only through the specified endpoints.</p>
            attributes_to_delete (list[capo_appstream.types.app_block_builder_attribute.AppBlockBuilderAttribute], optional): <p>The attributes to delete from the app block builder.</p>
            disable_imdsv1 (bool, optional): <p>Set to true to disable Instance Metadata Service Version 1 (IMDSv1) and enforce IMDSv2. Set to false to enable both IMDSv1 and IMDSv2.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_app_block_builder_request.UpdateAppBlockBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_app_block_builder_result.UpdateAppBlockBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_app_block_builder.async_update_app_block_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_app_block_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_app_block_builder.async_update_app_block_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAppBlockBuilder")
        )
        input_: capo_appstream.types.update_app_block_builder_request.UpdateAppBlockBuilderRequest = {}
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if platform is not None:
            input_["platform"] = platform
        if instance_type is not None:
            input_["instance_type"] = instance_type
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if enable_default_internet_access is not None:
            input_["enable_default_internet_access"] = enable_default_internet_access
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if access_endpoints is not None:
            input_["access_endpoints"] = access_endpoints
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete
        if disable_imdsv1 is not None:
            input_["disable_imdsv1"] = disable_imdsv1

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
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        icon_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        launch_path: Optional["capo_appstream.types.string.String"] = None,
        working_directory: Optional["capo_appstream.types.string.String"] = None,
        launch_parameters: Optional["capo_appstream.types.string.String"] = None,
        app_block_arn: Optional[
            "capo_appstream.types.app_block_arn.AppBlockArn"
        ] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.application_attributes.ApplicationAttributes"
        ] = None,
    ) -> "capo_appstream.types.update_application_result.UpdateApplicationResult":
        """<p>Updates the specified application.</p>

        Args:
            name (str, optional): <p>The name of the application. This name is visible to users when display name is not specified.</p>
            display_name (str, optional): <p>The display name of the application. This name is visible to users in the application catalog.</p>
            description (str, optional): <p>The description of the application.</p>
            icon_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The icon S3 location of the application.</p>
            launch_path (str, optional): <p>The launch path of the application.</p>
            working_directory (str, optional): <p>The working directory of the application.</p>
            launch_parameters (str, optional): <p>The launch parameters of the application.</p>
            app_block_arn (str, optional): <p>The ARN of the app block.</p>
            attributes_to_delete (list[capo_appstream.types.application_attribute.ApplicationAttribute], optional): <p>The attributes to delete for an application.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_application_request.UpdateApplicationRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_application_result.UpdateApplicationResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_application.async_update_application(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_application

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_application.async_update_application(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApplication")
        )
        input_: capo_appstream.types.update_application_request.UpdateApplicationRequest = {}
        if name is not None:
            input_["name"] = name
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if icon_s3_location is not None:
            input_["icon_s3_location"] = icon_s3_location
        if launch_path is not None:
            input_["launch_path"] = launch_path
        if working_directory is not None:
            input_["working_directory"] = working_directory
        if launch_parameters is not None:
            input_["launch_parameters"] = launch_parameters
        if app_block_arn is not None:
            input_["app_block_arn"] = app_block_arn
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_directory_config(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        directory_name: Optional[
            "capo_appstream.types.directory_name.DirectoryName"
        ] = None,
        organizational_unit_distinguished_names: Optional[
            "capo_appstream.types.organizational_unit_distinguished_names_list.OrganizationalUnitDistinguishedNamesList"
        ] = None,
        service_account_credentials: Optional[
            "capo_appstream.types.service_account_credentials.ServiceAccountCredentials"
        ] = None,
        certificate_based_auth_properties: Optional[
            "capo_appstream.types.certificate_based_auth_properties.CertificateBasedAuthProperties"
        ] = None,
    ) -> "capo_appstream.types.update_directory_config_result.UpdateDirectoryConfigResult":
        """<p>Updates the specified Directory Config object in WorkSpaces Applications. This object includes the configuration information required to join fleets and image builders to Microsoft Active Directory domains.</p>

        Args:
            directory_name (str, optional): <p>The name of the Directory Config object.</p>
            organizational_unit_distinguished_names (list[str], optional): <p>The distinguished names of the organizational units for computer accounts.</p>
            service_account_credentials (capo_appstream.types.service_account_credentials.ServiceAccountCredentials, optional): <p>The credentials for the service account used by the fleet or image builder to connect to the directory.</p>
            certificate_based_auth_properties (capo_appstream.types.certificate_based_auth_properties.CertificateBasedAuthProperties, optional): <p>The certificate-based authentication properties used to authenticate SAML 2.0 Identity Provider (IdP) user identities to Active Directory domain-joined streaming instances. Fallback is turned on by default when certificate-based authentication is <b>Enabled</b> . Fallback allows users to log in using their AD domain password if certificate-based authentication is unsuccessful, or to unlock a desktop lock screen. <b>Enabled_no_directory_login_fallback</b> enables certificate-based authentication, but does not allow users to log in using their AD domain password. Users will be disconnected to re-authenticate using certificates.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_directory_config_request.UpdateDirectoryConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_directory_config_result.UpdateDirectoryConfigResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_directory_config.async_update_directory_config(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_directory_config

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_directory_config.async_update_directory_config(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_appstream.types.update_directory_config_request.UpdateDirectoryConfigRequest",
        ) -> dict[str, Any]:
            import capo_appstream.types.update_directory_config_request

            return (
                capo_appstream.types.update_directory_config_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_appstream.types.update_directory_config_result.UpdateDirectoryConfigResult",
        ) -> dict[str, Any]:
            import capo_appstream.types.update_directory_config_result

            return (
                capo_appstream.types.update_directory_config_result._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateDirectoryConfig",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_appstream.types.update_directory_config_request.UpdateDirectoryConfigRequest = {}
        if directory_name is not None:
            input_["directory_name"] = directory_name
        if organizational_unit_distinguished_names is not None:
            input_["organizational_unit_distinguished_names"] = (
                organizational_unit_distinguished_names
            )
        if service_account_credentials is not None:
            input_["service_account_credentials"] = service_account_credentials
        if certificate_based_auth_properties is not None:
            input_["certificate_based_auth_properties"] = (
                certificate_based_auth_properties
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_entitlement(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        app_visibility: Optional[
            "capo_appstream.types.app_visibility.AppVisibility"
        ] = None,
        attributes: Optional[
            "capo_appstream.types.entitlement_attribute_list.EntitlementAttributeList"
        ] = None,
    ) -> "capo_appstream.types.update_entitlement_result.UpdateEntitlementResult":
        """<p>Updates the specified entitlement.</p>

        Args:
            name (str, optional): <p>The name of the entitlement.</p>
            stack_name (str, optional): <p>The name of the stack with which the entitlement is associated.</p>
            description (str, optional): <p>The description of the entitlement.</p>
            app_visibility (capo_appstream.types.app_visibility.AppVisibility, optional): <p>Specifies whether all or only selected apps are entitled.</p>
            attributes (list[capo_appstream.types.entitlement_attribute.EntitlementAttribute], optional): <p>The attributes of the entitlement.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.entitlement_not_found_exception.EntitlementNotFoundException: <p>The entitlement can't be found.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_entitlement_request.UpdateEntitlementRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_entitlement_result.UpdateEntitlementResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_entitlement.async_update_entitlement(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_entitlement

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_entitlement.async_update_entitlement(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEntitlement")
        )
        input_: capo_appstream.types.update_entitlement_request.UpdateEntitlementRequest = {}
        if name is not None:
            input_["name"] = name
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if description is not None:
            input_["description"] = description
        if app_visibility is not None:
            input_["app_visibility"] = app_visibility
        if attributes is not None:
            input_["attributes"] = attributes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_fleet(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        image_name: Optional["capo_appstream.types.string.String"] = None,
        image_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        instance_type: Optional["capo_appstream.types.string.String"] = None,
        compute_capacity: Optional[
            "capo_appstream.types.compute_capacity.ComputeCapacity"
        ] = None,
        vpc_config: Optional["capo_appstream.types.vpc_config.VpcConfig"] = None,
        max_user_duration_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        disconnect_timeout_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        delete_vpc_config: Optional["capo_appstream.types.boolean.Boolean"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        enable_default_internet_access: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        domain_join_info: Optional[
            "capo_appstream.types.domain_join_info.DomainJoinInfo"
        ] = None,
        idle_disconnect_timeout_in_seconds: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.fleet_attributes.FleetAttributes"
        ] = None,
        iam_role_arn: Optional["capo_appstream.types.arn.Arn"] = None,
        stream_view: Optional["capo_appstream.types.stream_view.StreamView"] = None,
        platform: Optional["capo_appstream.types.platform_type.PlatformType"] = None,
        max_concurrent_sessions: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        usb_device_filter_strings: Optional[
            "capo_appstream.types.usb_device_filter_strings.UsbDeviceFilterStrings"
        ] = None,
        session_script_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        max_sessions_per_instance: Optional[
            "capo_appstream.types.integer.Integer"
        ] = None,
        disable_imdsv1: Optional[
            "capo_appstream.types.boolean_object.BooleanObject"
        ] = None,
        root_volume_config: Optional[
            "capo_appstream.types.volume_config.VolumeConfig"
        ] = None,
    ) -> "capo_appstream.types.update_fleet_result.UpdateFleetResult":
        """<p>Updates the specified fleet.</p> <p>If the fleet is in the <code>STOPPED</code> state, you can update any attribute except the fleet name.</p> <p>If the fleet is in the <code>RUNNING</code> state, you can update the following based on the fleet type:</p> <ul> <li> <p>Always-On and On-Demand fleet types</p> <p>You can update the <code>DisplayName</code>, <code>ComputeCapacity</code>, <code>ImageARN</code>, <code>ImageName</code>, <code>IdleDisconnectTimeoutInSeconds</code>, and <code>RootVolumeConfig</code>, and <code>DisconnectTimeoutInSeconds</code> attributes.</p> </li> <li> <p>Elastic fleet type</p> <p>You can update the <code>DisplayName</code>, <code>IdleDisconnectTimeoutInSeconds</code>, <code>DisconnectTimeoutInSeconds</code>, <code>MaxConcurrentSessions</code>, <code>SessionScriptS3Location</code> and <code>UsbDeviceFilterStrings</code> attributes.</p> </li> </ul> <p>If the fleet is in the <code>STARTING</code> or <code>STOPPED</code> state, you can't update it.</p>

        Args:
            image_name (str, optional): <p>The name of the image used to create the fleet.</p>
            image_arn (str, optional): <p>The ARN of the public, private, or shared image to use.</p>
            name (str, optional): <p>A unique name for the fleet.</p>
            instance_type (str, optional): <p>The instance type to use when launching fleet instances. The following instance types are available:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> <li> <p>stream.compute.large</p> </li> <li> <p>stream.compute.xlarge</p> </li> <li> <p>stream.compute.2xlarge</p> </li> <li> <p>stream.compute.4xlarge</p> </li> <li> <p>stream.compute.8xlarge</p> </li> <li> <p>stream.memory.large</p> </li> <li> <p>stream.memory.xlarge</p> </li> <li> <p>stream.memory.2xlarge</p> </li> <li> <p>stream.memory.4xlarge</p> </li> <li> <p>stream.memory.8xlarge</p> </li> <li> <p>stream.memory.z1d.large</p> </li> <li> <p>stream.memory.z1d.xlarge</p> </li> <li> <p>stream.memory.z1d.2xlarge</p> </li> <li> <p>stream.memory.z1d.3xlarge</p> </li> <li> <p>stream.memory.z1d.6xlarge</p> </li> <li> <p>stream.memory.z1d.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.xlarge</p> </li> <li> <p>stream.graphics.g4dn.2xlarge</p> </li> <li> <p>stream.graphics.g4dn.4xlarge</p> </li> <li> <p>stream.graphics.g4dn.8xlarge</p> </li> <li> <p>stream.graphics.g4dn.12xlarge</p> </li> <li> <p>stream.graphics.g4dn.16xlarge</p> </li> <li> <p>stream.graphics.g5.xlarge</p> </li> <li> <p>stream.graphics.g5.2xlarge</p> </li> <li> <p>stream.graphics.g5.4xlarge</p> </li> <li> <p>stream.graphics.g5.8xlarge</p> </li> <li> <p>stream.graphics.g5.16xlarge</p> </li> <li> <p>stream.graphics.g5.12xlarge</p> </li> <li> <p>stream.graphics.g5.24xlarge</p> </li> <li> <p>stream.graphics.g6.xlarge</p> </li> <li> <p>stream.graphics.g6.2xlarge</p> </li> <li> <p>stream.graphics.g6.4xlarge</p> </li> <li> <p>stream.graphics.g6.8xlarge</p> </li> <li> <p>stream.graphics.g6.16xlarge</p> </li> <li> <p>stream.graphics.g6.12xlarge</p> </li> <li> <p>stream.graphics.g6.24xlarge</p> </li> <li> <p>stream.graphics.gr6.4xlarge</p> </li> <li> <p>stream.graphics.gr6.8xlarge</p> </li> <li> <p>stream.graphics.g6f.large</p> </li> <li> <p>stream.graphics.g6f.xlarge</p> </li> <li> <p>stream.graphics.g6f.2xlarge</p> </li> <li> <p>stream.graphics.g6f.4xlarge</p> </li> <li> <p>stream.graphics.gr6f.4xlarge</p> </li> <li> <p>stream.graphics.g7.2xlarge</p> </li> <li> <p>stream.graphics.g7.4xlarge</p> </li> <li> <p>stream.graphics.g7.8xlarge</p> </li> <li> <p>stream.graphics.g7.12xlarge</p> </li> <li> <p>stream.graphics.g7.24xlarge</p> </li> <li> <p>stream.graphics.g7.48xlarge</p> </li> </ul> <p>The following instance types are available for Elastic fleets:</p> <ul> <li> <p>stream.standard.small</p> </li> <li> <p>stream.standard.medium</p> </li> <li> <p>stream.standard.large</p> </li> <li> <p>stream.standard.xlarge</p> </li> <li> <p>stream.standard.2xlarge</p> </li> </ul>
            compute_capacity (capo_appstream.types.compute_capacity.ComputeCapacity, optional): <p>The desired capacity for the fleet. This is not allowed for Elastic fleets.</p>
            vpc_config (capo_appstream.types.vpc_config.VpcConfig, optional): <p>The VPC configuration for the fleet. This is required for Elastic fleets, but not required for other fleet types. Elastic fleets require that you specify at least two subnets in different availability zones. </p>
            max_user_duration_in_seconds (int, optional): <p>The maximum amount of time that a streaming session can remain active, in seconds. If users are still connected to a streaming instance five minutes before this limit is reached, they are prompted to save any open documents before being disconnected. After this time elapses, the instance is terminated and replaced by a new instance.</p> <p>Specify a value between 600 and 432000.</p>
            disconnect_timeout_in_seconds (int, optional): <p>The amount of time that a streaming session remains active after users disconnect. If users try to reconnect to the streaming session after a disconnection or network interruption within this time interval, they are connected to their previous session. Otherwise, they are connected to a new session with a new streaming instance. </p> <p>Specify a value between 60 and 432000.</p>
            delete_vpc_config (bool, optional): <p>Deletes the VPC association for the specified fleet.</p>
            description (str, optional): <p>The description to display.</p>
            display_name (str, optional): <p>The fleet name to display.</p>
            enable_default_internet_access (bool, optional): <p>Enables or disables default internet access for the fleet.</p>
            domain_join_info (capo_appstream.types.domain_join_info.DomainJoinInfo, optional): <p>The name of the directory and organizational unit (OU) to use to join the fleet to a Microsoft Active Directory domain. </p>
            idle_disconnect_timeout_in_seconds (int, optional): <p>The amount of time that users can be idle (inactive) before they are disconnected from their streaming session and the <code>DisconnectTimeoutInSeconds</code> time interval begins. Users are notified before they are disconnected due to inactivity. If users try to reconnect to the streaming session before the time interval specified in <code>DisconnectTimeoutInSeconds</code> elapses, they are connected to their previous session. Users are considered idle when they stop providing keyboard or mouse input during their streaming session. File uploads and downloads, audio in, audio out, and pixels changing do not qualify as user activity. If users continue to be idle after the time interval in <code>IdleDisconnectTimeoutInSeconds</code> elapses, they are disconnected. </p> <p>To prevent users from being disconnected due to inactivity, specify a value of 0. Otherwise, specify a value between 60 and 36000. The default value is 0.</p> <note> <p>If you enable this feature, we recommend that you specify a value that corresponds exactly to a whole number of minutes (for example, 60, 120, and 180). If you don't do this, the value is rounded to the nearest minute. For example, if you specify a value of 70, users are disconnected after 1 minute of inactivity. If you specify a value that is at the midpoint between two different minutes, the value is rounded up. For example, if you specify a value of 90, users are disconnected after 2 minutes of inactivity. </p> </note>
            attributes_to_delete (list[capo_appstream.types.fleet_attribute.FleetAttribute], optional): <p>The fleet attributes to delete.</p>
            iam_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role to apply to the fleet. To assume a role, a fleet instance calls the AWS Security Token Service (STS) <code>AssumeRole</code> API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. WorkSpaces Applications retrieves the temporary credentials and creates the <b>appstream_machine_role</b> credential profile on the instance.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/appstream2/latest/developerguide/using-iam-roles-to-grant-permissions-to-applications-scripts-streaming-instances.html">Using an IAM Role to Grant Permissions to Applications and Scripts Running on WorkSpaces Applications Streaming Instances</a> in the <i>Amazon WorkSpaces Applications Administration Guide</i>.</p>
            stream_view (capo_appstream.types.stream_view.StreamView, optional): <p>The WorkSpaces Applications view that is displayed to your users when they stream from the fleet. When <code>APP</code> is specified, only the windows of applications opened by users display. When <code>DESKTOP</code> is specified, the standard desktop that is provided by the operating system displays.</p> <p>The default value is <code>APP</code>.</p>
            platform (capo_appstream.types.platform_type.PlatformType, optional): <p>The platform of the fleet. WINDOWS_SERVER_2019, AMAZON_LINUX2 and UBUNTU_PRO_2404 are supported for Elastic fleets. </p>
            max_concurrent_sessions (int, optional): <p>The maximum number of concurrent sessions for a fleet.</p>
            usb_device_filter_strings (list[str], optional): <p>The USB device filter strings that specify which USB devices a user can redirect to the fleet streaming session, when using the Windows native client. This is allowed but not required for Elastic fleets.</p>
            session_script_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The S3 location of the session scripts configuration zip file. This only applies to Elastic fleets. </p>
            max_sessions_per_instance (int, optional): <p>The maximum number of user sessions on an instance. This only applies to multi-session fleets.</p>
            disable_imdsv1 (bool, optional): <p>Set to true to disable Instance Metadata Service Version 1 (IMDSv1) and enforce IMDSv2. Set to false to enable both IMDSv1 and IMDSv2.</p> <note> <p>Before disabling IMDSv1, ensure your WorkSpaces Applications images are running the agent version or managed image update released on or after January 16, 2024 to support IMDSv2 enforcement.</p> </note>
            root_volume_config (capo_appstream.types.volume_config.VolumeConfig, optional): <p>The updated configuration for the root volume of fleet instances. Note that volume size cannot be decreased below the image volume size.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_fleet_request.UpdateFleetRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_fleet_result.UpdateFleetResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_fleet.async_update_fleet(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_fleet

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_fleet.async_update_fleet(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateFleet")
        )
        input_: capo_appstream.types.update_fleet_request.UpdateFleetRequest = {}
        if image_name is not None:
            input_["image_name"] = image_name
        if image_arn is not None:
            input_["image_arn"] = image_arn
        if name is not None:
            input_["name"] = name
        if instance_type is not None:
            input_["instance_type"] = instance_type
        if compute_capacity is not None:
            input_["compute_capacity"] = compute_capacity
        if vpc_config is not None:
            input_["vpc_config"] = vpc_config
        if max_user_duration_in_seconds is not None:
            input_["max_user_duration_in_seconds"] = max_user_duration_in_seconds
        if disconnect_timeout_in_seconds is not None:
            input_["disconnect_timeout_in_seconds"] = disconnect_timeout_in_seconds
        if delete_vpc_config is not None:
            input_["delete_vpc_config"] = delete_vpc_config
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if enable_default_internet_access is not None:
            input_["enable_default_internet_access"] = enable_default_internet_access
        if domain_join_info is not None:
            input_["domain_join_info"] = domain_join_info
        if idle_disconnect_timeout_in_seconds is not None:
            input_["idle_disconnect_timeout_in_seconds"] = (
                idle_disconnect_timeout_in_seconds
            )
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete
        if iam_role_arn is not None:
            input_["iam_role_arn"] = iam_role_arn
        if stream_view is not None:
            input_["stream_view"] = stream_view
        if platform is not None:
            input_["platform"] = platform
        if max_concurrent_sessions is not None:
            input_["max_concurrent_sessions"] = max_concurrent_sessions
        if usb_device_filter_strings is not None:
            input_["usb_device_filter_strings"] = usb_device_filter_strings
        if session_script_s3_location is not None:
            input_["session_script_s3_location"] = session_script_s3_location
        if max_sessions_per_instance is not None:
            input_["max_sessions_per_instance"] = max_sessions_per_instance
        if disable_imdsv1 is not None:
            input_["disable_imdsv1"] = disable_imdsv1
        if root_volume_config is not None:
            input_["root_volume_config"] = root_volume_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_image_builder(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        agent_access_config: Optional[
            "capo_appstream.types.image_builder_agent_access_config_for_update.ImageBuilderAgentAccessConfigForUpdate"
        ] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.image_builder_attributes.ImageBuilderAttributes"
        ] = None,
    ) -> "capo_appstream.types.update_image_builder_result.UpdateImageBuilderResult":
        """<p>Updates the specified fields for the specified image builder. The image builder must be in the STOPPED state.</p>

        Args:
            name (str, optional): <p>The name of the image builder.</p>
            description (str, optional): <p>The description to display.</p>
            display_name (str, optional): <p>The image builder name to display.</p>
            agent_access_config (capo_appstream.types.image_builder_agent_access_config_for_update.ImageBuilderAgentAccessConfigForUpdate, optional): <p>The configuration for agent access on the image builder. Specify this to update agent access settings. To remove agent access, use AttributesToDelete with the AGENT_ACCESS_CONFIG value.</p>
            attributes_to_delete (list[capo_appstream.types.image_builder_attribute.ImageBuilderAttribute], optional): <p>The image builder attributes to delete.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.request_limit_exceeded_exception.RequestLimitExceededException: <p>WorkSpaces Applications can't process the request right now because this operation is being throttled. Try again later.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_image_builder_request.UpdateImageBuilderRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_image_builder_result.UpdateImageBuilderResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_image_builder.async_update_image_builder(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_image_builder

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_image_builder.async_update_image_builder(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateImageBuilder")
        )
        input_: capo_appstream.types.update_image_builder_request.UpdateImageBuilderRequest = {}
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if display_name is not None:
            input_["display_name"] = display_name
        if agent_access_config is not None:
            input_["agent_access_config"] = agent_access_config
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_image_permissions(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        name: Optional["capo_appstream.types.name.Name"] = None,
        shared_account_id: Optional[
            "capo_appstream.types.aws_account_id.AwsAccountId"
        ] = None,
        image_permissions: Optional[
            "capo_appstream.types.image_permissions.ImagePermissions"
        ] = None,
    ) -> "capo_appstream.types.update_image_permissions_result.UpdateImagePermissionsResult":
        """<p>Adds or updates permissions for the specified private image. </p>

        Args:
            name (str, optional): <p>The name of the private image.</p>
            shared_account_id (str, optional): <p>The 12-digit identifier of the AWS account for which you want add or update image permissions.</p>
            image_permissions (capo_appstream.types.image_permissions.ImagePermissions, optional): <p>The permissions for the image.</p>

        Raises:
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.resource_not_available_exception.ResourceNotAvailableException: <p>The specified resource exists and is not in use, but isn't available.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_image_permissions_request.UpdateImagePermissionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_image_permissions_result.UpdateImagePermissionsResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_image_permissions.async_update_image_permissions(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_image_permissions

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_image_permissions.async_update_image_permissions(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateImagePermissions")
        )
        input_: capo_appstream.types.update_image_permissions_request.UpdateImagePermissionsRequest = {}
        if name is not None:
            input_["name"] = name
        if shared_account_id is not None:
            input_["shared_account_id"] = shared_account_id
        if image_permissions is not None:
            input_["image_permissions"] = image_permissions

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        display_name: Optional["capo_appstream.types.display_name.DisplayName"] = None,
        description: Optional["capo_appstream.types.description.Description"] = None,
        name: Optional["capo_appstream.types.string.String"] = None,
        storage_connectors: Optional[
            "capo_appstream.types.storage_connector_list.StorageConnectorList"
        ] = None,
        delete_storage_connectors: Optional[
            "capo_appstream.types.boolean.Boolean"
        ] = None,
        redirect_url: Optional["capo_appstream.types.redirect_url.RedirectURL"] = None,
        feedback_url: Optional["capo_appstream.types.feedback_url.FeedbackURL"] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.stack_attributes.StackAttributes"
        ] = None,
        user_settings: Optional[
            "capo_appstream.types.user_setting_list.UserSettingList"
        ] = None,
        application_settings: Optional[
            "capo_appstream.types.application_settings.ApplicationSettings"
        ] = None,
        access_endpoints: Optional[
            "capo_appstream.types.access_endpoint_list.AccessEndpointList"
        ] = None,
        embed_host_domains: Optional[
            "capo_appstream.types.embed_host_domains.EmbedHostDomains"
        ] = None,
        streaming_experience_settings: Optional[
            "capo_appstream.types.streaming_experience_settings.StreamingExperienceSettings"
        ] = None,
        content_redirection: Optional[
            "capo_appstream.types.content_redirection.ContentRedirection"
        ] = None,
        web_authn_redirection: Optional[
            "capo_appstream.types.web_authn_redirection.WebAuthnRedirection"
        ] = None,
        agent_access_config: Optional[
            "capo_appstream.types.agent_access_config_for_update.AgentAccessConfigForUpdate"
        ] = None,
        storage_connector_authentication: Optional[
            "capo_appstream.types.storage_connector_authentication.StorageConnectorAuthentication"
        ] = None,
        network_optimizer_configuration: Optional[
            "capo_appstream.types.network_optimizer_configuration.NetworkOptimizerConfiguration"
        ] = None,
    ) -> "capo_appstream.types.update_stack_result.UpdateStackResult":
        """<p>Updates the specified fields for the specified stack.</p>

        Args:
            display_name (str, optional): <p>The stack name to display.</p>
            description (str, optional): <p>The description to display.</p>
            name (str, optional): <p>The name of the stack.</p>
            storage_connectors (list[capo_appstream.types.storage_connector.StorageConnector], optional): <p>The storage connectors to enable.</p>
            delete_storage_connectors (bool, optional): <p>Deletes the storage connectors currently enabled for the stack.</p>
            redirect_url (str, optional): <p>The URL that users are redirected to after their streaming session ends.</p>
            feedback_url (str, optional): <p>The URL that users are redirected to after they choose the Send Feedback link. If no URL is specified, no Send Feedback link is displayed.</p>
            attributes_to_delete (list[capo_appstream.types.stack_attribute.StackAttribute], optional): <p>The stack attributes to delete.</p>
            user_settings (list[capo_appstream.types.user_setting.UserSetting], optional): <p>The actions that are enabled or disabled for users during their streaming sessions. By default, these actions are enabled.</p>
            application_settings (capo_appstream.types.application_settings.ApplicationSettings, optional): <p>The persistent application settings for users of a stack. When these settings are enabled, changes that users make to applications and Windows settings are automatically saved after each session and applied to the next session.</p>
            access_endpoints (list[capo_appstream.types.access_endpoint.AccessEndpoint], optional): <p>The list of interface VPC endpoint (interface endpoint) objects. Users of the stack can connect to WorkSpaces Applications only through the specified endpoints.</p>
            embed_host_domains (list[str], optional): <p>The domains where WorkSpaces Applications streaming sessions can be embedded in an iframe. You must approve the domains that you want to host embedded WorkSpaces Applications streaming sessions. </p>
            streaming_experience_settings (capo_appstream.types.streaming_experience_settings.StreamingExperienceSettings, optional): <p>The streaming protocol you want your stack to prefer. This can be UDP or TCP. Currently, UDP is only supported in the Windows native client.</p>
            content_redirection (capo_appstream.types.content_redirection.ContentRedirection, optional): <p>Configuration for bidirectional URL redirection between the streaming session and the local client. Use HostToClient to redirect URLs from the remote desktop to the local browser.</p>
            web_authn_redirection (capo_appstream.types.web_authn_redirection.WebAuthnRedirection, optional): <p>Configuration for WebAuthn redirection between the streaming session and the user's local device. Use ProcessCompatibilityList to specify which processes can use WebAuthn redirection on Windows fleets. To remove WebAuthn redirection, use AttributesToDelete with the WEB_AUTHN_REDIRECTION value.</p>
            agent_access_config (capo_appstream.types.agent_access_config_for_update.AgentAccessConfigForUpdate, optional): <p>The configuration for agent access on the stack. Specify this to update agent access settings. To remove agent access, use AttributesToDelete with the AGENT_ACCESS_CONFIG value.</p>
            storage_connector_authentication (capo_appstream.types.storage_connector_authentication.StorageConnectorAuthentication, optional): <p>Specifies whether users' cloud storage authentication persists across streaming sessions. When you specify FORCE_REAUTHENTICATION, WorkSpaces Applications removes the stored authentication for the stack's OneDrive and Google Drive connectors when a user's session ends. The user links their cloud storage again on their next session. To clear this attribute, add STORAGE_CONNECTOR_AUTHENTICATION to AttributesToDelete.</p>
            network_optimizer_configuration (capo_appstream.types.network_optimizer_configuration.NetworkOptimizerConfiguration, optional): <p>The network optimization configuration for the stack. If you omit this parameter, the current configuration is unchanged. To return the stack to the AWS default, use AttributesToDelete with the NETWORK_OPTIMIZER_CONFIGURATION value.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.incompatible_image_exception.IncompatibleImageException: <p>The image can't be updated because it's not compatible for updates.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.invalid_role_exception.InvalidRoleException: <p>The specified role is invalid.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_in_use_exception.ResourceInUseException: <p>The specified resource is in use.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_stack_request.UpdateStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_stack_result.UpdateStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_stack.async_update_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_stack.async_update_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateStack")
        )
        input_: capo_appstream.types.update_stack_request.UpdateStackRequest = {}
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if name is not None:
            input_["name"] = name
        if storage_connectors is not None:
            input_["storage_connectors"] = storage_connectors
        if delete_storage_connectors is not None:
            input_["delete_storage_connectors"] = delete_storage_connectors
        if redirect_url is not None:
            input_["redirect_url"] = redirect_url
        if feedback_url is not None:
            input_["feedback_url"] = feedback_url
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete
        if user_settings is not None:
            input_["user_settings"] = user_settings
        if application_settings is not None:
            input_["application_settings"] = application_settings
        if access_endpoints is not None:
            input_["access_endpoints"] = access_endpoints
        if embed_host_domains is not None:
            input_["embed_host_domains"] = embed_host_domains
        if streaming_experience_settings is not None:
            input_["streaming_experience_settings"] = streaming_experience_settings
        if content_redirection is not None:
            input_["content_redirection"] = content_redirection
        if web_authn_redirection is not None:
            input_["web_authn_redirection"] = web_authn_redirection
        if agent_access_config is not None:
            input_["agent_access_config"] = agent_access_config
        if storage_connector_authentication is not None:
            input_["storage_connector_authentication"] = (
                storage_connector_authentication
            )
        if network_optimizer_configuration is not None:
            input_["network_optimizer_configuration"] = network_optimizer_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_theme_for_stack(
        self,
        *,
        config_overrides: Optional[AsyncAppStreamClientConfig] = None,
        stack_name: Optional["capo_appstream.types.name.Name"] = None,
        footer_links: Optional[
            "capo_appstream.types.theme_footer_links.ThemeFooterLinks"
        ] = None,
        title_text: Optional[
            "capo_appstream.types.theme_title_text.ThemeTitleText"
        ] = None,
        theme_styling: Optional[
            "capo_appstream.types.theme_styling.ThemeStyling"
        ] = None,
        organization_logo_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        favicon_s3_location: Optional[
            "capo_appstream.types.s3_location.S3Location"
        ] = None,
        state: Optional["capo_appstream.types.theme_state.ThemeState"] = None,
        attributes_to_delete: Optional[
            "capo_appstream.types.theme_attributes.ThemeAttributes"
        ] = None,
    ) -> "capo_appstream.types.update_theme_for_stack_result.UpdateThemeForStackResult":
        """<p>Updates custom branding that customizes the appearance of the streaming application catalog page.</p>

        Args:
            stack_name (str, optional): <p>The name of the stack for the theme.</p>
            footer_links (list[capo_appstream.types.theme_footer_link.ThemeFooterLink], optional): <p>The links that are displayed in the footer of the streaming application catalog page. These links are helpful resources for users, such as the organization's IT support and product marketing sites.</p>
            title_text (str, optional): <p>The title that is displayed at the top of the browser tab during users' application streaming sessions.</p>
            theme_styling (capo_appstream.types.theme_styling.ThemeStyling, optional): <p>The color theme that is applied to website links, text, and buttons. These colors are also applied as accents in the background for the streaming application catalog page.</p>
            organization_logo_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The organization logo that appears on the streaming application catalog page.</p>
            favicon_s3_location (capo_appstream.types.s3_location.S3Location, optional): <p>The S3 location of the favicon. The favicon enables users to recognize their application streaming site in a browser full of tabs or bookmarks. It is displayed at the top of the browser tab for the application streaming site during users' streaming sessions.</p>
            state (capo_appstream.types.theme_state.ThemeState, optional): <p>Specifies whether custom branding should be applied to catalog page or not.</p>
            attributes_to_delete (list[capo_appstream.types.theme_attribute.ThemeAttribute], optional): <p>The attributes to delete.</p>

        Raises:
            capo_appstream.errors.concurrent_modification_exception.ConcurrentModificationException: <p>An API error occurred. Wait a few minutes and try again.</p>
            capo_appstream.errors.invalid_account_status_exception.InvalidAccountStatusException: <p>The resource cannot be created because your AWS account is suspended. For assistance, contact AWS Support. </p>
            capo_appstream.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException: <p>Indicates an incorrect combination of parameters, or a missing parameter.</p>
            capo_appstream.errors.limit_exceeded_exception.LimitExceededException: <p>The requested limit exceeds the permitted limit for an account.</p>
            capo_appstream.errors.operation_not_permitted_exception.OperationNotPermittedException: <p>The attempted operation is not permitted.</p>
            capo_appstream.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found.</p>
            capo_appstream.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_appstream.types.update_theme_for_stack_request.UpdateThemeForStackRequest]",
        ) -> AsyncOperationResponse[
            "capo_appstream.types.update_theme_for_stack_result.UpdateThemeForStackResult"
        ]:
            if req.options.protocol == "awsJson1_1":
                import capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.aws_json1_1.update_theme_for_stack.async_update_theme_for_stack(
                    req.options, req.input
                )
            elif req.options.protocol == "rpcv2Cbor":
                import capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_theme_for_stack

                (
                    output,
                    http_response,
                ) = await capo_appstream._operations.photon_admin_proxy_service.rpcv2_cbor.update_theme_for_stack.async_update_theme_for_stack(
                    req.options, req.input
                )
            else:
                raise ValueError(f"unknown protocol {req.options.protocol!r}")
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateThemeForStack")
        )
        input_: capo_appstream.types.update_theme_for_stack_request.UpdateThemeForStackRequest = {}
        if stack_name is not None:
            input_["stack_name"] = stack_name
        if footer_links is not None:
            input_["footer_links"] = footer_links
        if title_text is not None:
            input_["title_text"] = title_text
        if theme_styling is not None:
            input_["theme_styling"] = theme_styling
        if organization_logo_s3_location is not None:
            input_["organization_logo_s3_location"] = organization_logo_s3_location
        if favicon_s3_location is not None:
            input_["favicon_s3_location"] = favicon_s3_location
        if state is not None:
            input_["state"] = state
        if attributes_to_delete is not None:
            input_["attributes_to_delete"] = attributes_to_delete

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
