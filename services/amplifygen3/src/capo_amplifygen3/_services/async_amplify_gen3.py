"""Generated from Smithy shape ``com.amazonaws.amplifygen3#Omega``."""

import datetime
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_amplifygen3._auth._signers
import capo_amplifygen3._auth._sigv4
from capo_amplifygen3._auth._identity import Credentials
from capo_amplifygen3._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_amplifygen3._auth._zapros_handler import AuthMiddleware
from capo_amplifygen3._pagination import resolve_path as _resolve_path
from capo_amplifygen3._resources.omega.app import AsyncApp
from capo_amplifygen3._resources.omega.integration_configuration import (
    AsyncIntegrationConfiguration,
)
from capo_amplifygen3._resources.omega.integration_connection import (
    AsyncIntegrationConnection,
)
from capo_amplifygen3._resources.omega.network_connector import AsyncNetworkConnector
from capo_amplifygen3._resources.omega.source_upload import AsyncSourceUpload
from capo_amplifygen3._services._aws_config import aaws_config
from capo_amplifygen3._services._pipeline import (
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
    import capo_amplifygen3.types.accept_fork_pull_request_deployment_request
    import capo_amplifygen3.types.accept_fork_pull_request_deployment_response
    import capo_amplifygen3.types.access_control_rule
    import capo_amplifygen3.types.access_control_scope
    import capo_amplifygen3.types.access_control_summary
    import capo_amplifygen3.types.alias_name
    import capo_amplifygen3.types.alias_summary
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.api_key_status
    import capo_amplifygen3.types.api_key_summary
    import capo_amplifygen3.types.app_backend_request
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_source_config_request
    import capo_amplifygen3.types.app_summary
    import capo_amplifygen3.types.app_update_source_config_request
    import capo_amplifygen3.types.app_update_web_config_request
    import capo_amplifygen3.types.app_web_config_request
    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.branch_name
    import capo_amplifygen3.types.branch_summary
    import capo_amplifygen3.types.cache_tag_list
    import capo_amplifygen3.types.cancel_gradual_rollout_request
    import capo_amplifygen3.types.cancel_gradual_rollout_response
    import capo_amplifygen3.types.client_token
    import capo_amplifygen3.types.commit_sha
    import capo_amplifygen3.types.connection_id
    import capo_amplifygen3.types.connector_reference_summary
    import capo_amplifygen3.types.create_app_request
    import capo_amplifygen3.types.create_app_response
    import capo_amplifygen3.types.create_deployment_request
    import capo_amplifygen3.types.create_deployment_response
    import capo_amplifygen3.types.create_domain_association_request
    import capo_amplifygen3.types.create_domain_association_response
    import capo_amplifygen3.types.create_environment_request
    import capo_amplifygen3.types.create_environment_response
    import capo_amplifygen3.types.create_integration_configuration_request
    import capo_amplifygen3.types.create_integration_configuration_response
    import capo_amplifygen3.types.create_integration_connection_request
    import capo_amplifygen3.types.create_integration_connection_response
    import capo_amplifygen3.types.create_network_connector_request
    import capo_amplifygen3.types.create_network_connector_response
    import capo_amplifygen3.types.create_source_upload_request
    import capo_amplifygen3.types.create_source_upload_response
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.default_environments_configuration
    import capo_amplifygen3.types.delete_alias_request
    import capo_amplifygen3.types.delete_alias_response
    import capo_amplifygen3.types.delete_app_request
    import capo_amplifygen3.types.delete_app_response
    import capo_amplifygen3.types.delete_backend_from_app_request
    import capo_amplifygen3.types.delete_backend_from_app_response
    import capo_amplifygen3.types.delete_branch_request
    import capo_amplifygen3.types.delete_branch_response
    import capo_amplifygen3.types.delete_deployment_request
    import capo_amplifygen3.types.delete_deployment_response
    import capo_amplifygen3.types.delete_domain_association_request
    import capo_amplifygen3.types.delete_domain_association_response
    import capo_amplifygen3.types.delete_environment_request
    import capo_amplifygen3.types.delete_environment_response
    import capo_amplifygen3.types.delete_environment_variables_request
    import capo_amplifygen3.types.delete_environment_variables_response
    import capo_amplifygen3.types.delete_git_connection_request
    import capo_amplifygen3.types.delete_identity_provider_config_request
    import capo_amplifygen3.types.delete_identity_provider_config_response
    import capo_amplifygen3.types.delete_integration_configuration_request
    import capo_amplifygen3.types.delete_integration_configuration_response
    import capo_amplifygen3.types.delete_integration_connection_request
    import capo_amplifygen3.types.delete_integration_connection_response
    import capo_amplifygen3.types.delete_network_connector_request
    import capo_amplifygen3.types.delete_network_connector_response
    import capo_amplifygen3.types.delete_source_upload_request
    import capo_amplifygen3.types.deployment_id
    import capo_amplifygen3.types.deployment_source_config_request
    import capo_amplifygen3.types.deployment_summary
    import capo_amplifygen3.types.description
    import capo_amplifygen3.types.disable_access_control_request
    import capo_amplifygen3.types.disable_access_control_response
    import capo_amplifygen3.types.dns_management_type
    import capo_amplifygen3.types.domain_association_account_summary
    import capo_amplifygen3.types.domain_association_summary
    import capo_amplifygen3.types.domain_connect_callback_url
    import capo_amplifygen3.types.enable_access_control_request
    import capo_amplifygen3.types.enable_access_control_response
    import capo_amplifygen3.types.environment_arn
    import capo_amplifygen3.types.environment_backend_config_request
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_network_config_request
    import capo_amplifygen3.types.environment_role_arn
    import capo_amplifygen3.types.environment_role_permission_mode
    import capo_amplifygen3.types.environment_source_config_request
    import capo_amplifygen3.types.environment_summary
    import capo_amplifygen3.types.environment_update_backend_request
    import capo_amplifygen3.types.environment_update_network_config_request
    import capo_amplifygen3.types.environment_update_source_config_request
    import capo_amplifygen3.types.environment_update_web_config_request
    import capo_amplifygen3.types.environment_variable_input_list
    import capo_amplifygen3.types.environment_variable_key_list
    import capo_amplifygen3.types.environment_variable_output
    import capo_amplifygen3.types.environment_web_config_request
    import capo_amplifygen3.types.expiration_period_seconds
    import capo_amplifygen3.types.get_access_control_request
    import capo_amplifygen3.types.get_access_control_response
    import capo_amplifygen3.types.get_alias_request
    import capo_amplifygen3.types.get_alias_response
    import capo_amplifygen3.types.get_api_key_request
    import capo_amplifygen3.types.get_api_key_response
    import capo_amplifygen3.types.get_app_request
    import capo_amplifygen3.types.get_app_response
    import capo_amplifygen3.types.get_branch_request
    import capo_amplifygen3.types.get_branch_response
    import capo_amplifygen3.types.get_deployment_request
    import capo_amplifygen3.types.get_deployment_response
    import capo_amplifygen3.types.get_domain_association_request
    import capo_amplifygen3.types.get_domain_association_response
    import capo_amplifygen3.types.get_domain_connect_url_request
    import capo_amplifygen3.types.get_domain_connect_url_response
    import capo_amplifygen3.types.get_environment_request
    import capo_amplifygen3.types.get_environment_response
    import capo_amplifygen3.types.get_environments_for_network_connector_request
    import capo_amplifygen3.types.get_environments_for_network_connector_response
    import capo_amplifygen3.types.get_file_request
    import capo_amplifygen3.types.get_file_response
    import capo_amplifygen3.types.get_folder_request
    import capo_amplifygen3.types.get_folder_response
    import capo_amplifygen3.types.get_identity_provider_config_request
    import capo_amplifygen3.types.get_identity_provider_config_response
    import capo_amplifygen3.types.get_integration_configuration_request
    import capo_amplifygen3.types.get_integration_configuration_response
    import capo_amplifygen3.types.get_integration_connection_request
    import capo_amplifygen3.types.get_integration_connection_response
    import capo_amplifygen3.types.get_network_connector_request
    import capo_amplifygen3.types.get_network_connector_response
    import capo_amplifygen3.types.get_restore_window_request
    import capo_amplifygen3.types.get_restore_window_response
    import capo_amplifygen3.types.get_source_upload_request
    import capo_amplifygen3.types.get_source_upload_response
    import capo_amplifygen3.types.git_branch_name
    import capo_amplifygen3.types.git_branch_summary
    import capo_amplifygen3.types.git_connection_summary
    import capo_amplifygen3.types.git_file_path
    import capo_amplifygen3.types.git_owner_name
    import capo_amplifygen3.types.git_provider
    import capo_amplifygen3.types.git_repository_name
    import capo_amplifygen3.types.git_repository_path
    import capo_amplifygen3.types.gradual_rollout_config
    import capo_amplifygen3.types.identity_provider_config_request
    import capo_amplifygen3.types.identity_provider_name
    import capo_amplifygen3.types.integration_arn
    import capo_amplifygen3.types.integration_configuration_summary
    import capo_amplifygen3.types.integration_connection_summary
    import capo_amplifygen3.types.integration_environment_variable_input_list
    import capo_amplifygen3.types.integration_environment_variable_key_list
    import capo_amplifygen3.types.integration_name
    import capo_amplifygen3.types.integration_type
    import capo_amplifygen3.types.integration_type_id
    import capo_amplifygen3.types.list_access_controls_request
    import capo_amplifygen3.types.list_access_controls_response
    import capo_amplifygen3.types.list_aliases_request
    import capo_amplifygen3.types.list_aliases_response
    import capo_amplifygen3.types.list_api_keys_request
    import capo_amplifygen3.types.list_api_keys_response
    import capo_amplifygen3.types.list_apps_request
    import capo_amplifygen3.types.list_apps_response
    import capo_amplifygen3.types.list_branches_request
    import capo_amplifygen3.types.list_branches_response
    import capo_amplifygen3.types.list_deployments_for_app_request
    import capo_amplifygen3.types.list_deployments_for_app_response
    import capo_amplifygen3.types.list_deployments_for_environment_request
    import capo_amplifygen3.types.list_deployments_for_environment_response
    import capo_amplifygen3.types.list_domain_associations_for_account_request
    import capo_amplifygen3.types.list_domain_associations_for_account_response
    import capo_amplifygen3.types.list_domain_associations_for_app_request
    import capo_amplifygen3.types.list_domain_associations_for_app_response
    import capo_amplifygen3.types.list_environment_variables_request
    import capo_amplifygen3.types.list_environment_variables_response
    import capo_amplifygen3.types.list_environments_request
    import capo_amplifygen3.types.list_environments_response
    import capo_amplifygen3.types.list_git_branches_request
    import capo_amplifygen3.types.list_git_branches_response
    import capo_amplifygen3.types.list_git_connections_request
    import capo_amplifygen3.types.list_git_connections_response
    import capo_amplifygen3.types.list_integration_configurations_request
    import capo_amplifygen3.types.list_integration_configurations_response
    import capo_amplifygen3.types.list_integration_connections_request
    import capo_amplifygen3.types.list_integration_connections_response
    import capo_amplifygen3.types.list_integration_types_request
    import capo_amplifygen3.types.list_integration_types_response
    import capo_amplifygen3.types.list_network_connectors_request
    import capo_amplifygen3.types.list_network_connectors_response
    import capo_amplifygen3.types.list_plan_violations_request
    import capo_amplifygen3.types.list_plan_violations_response
    import capo_amplifygen3.types.list_repositories_request
    import capo_amplifygen3.types.list_repositories_response
    import capo_amplifygen3.types.list_source_uploads_request
    import capo_amplifygen3.types.list_source_uploads_response
    import capo_amplifygen3.types.list_tags_for_resource_request
    import capo_amplifygen3.types.list_tags_for_resource_response
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.network_connector_name
    import capo_amplifygen3.types.network_connector_role_arn
    import capo_amplifygen3.types.network_connector_status
    import capo_amplifygen3.types.network_connector_summary
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.oidc_client_secret
    import capo_amplifygen3.types.plan_tier
    import capo_amplifygen3.types.plan_violation
    import capo_amplifygen3.types.publishable_key_action
    import capo_amplifygen3.types.pull_request_number
    import capo_amplifygen3.types.put_environment_variables_request
    import capo_amplifygen3.types.put_environment_variables_response
    import capo_amplifygen3.types.put_identity_provider_config_request
    import capo_amplifygen3.types.put_identity_provider_config_response
    import capo_amplifygen3.types.repository_summary
    import capo_amplifygen3.types.reset_cache_input
    import capo_amplifygen3.types.reset_cache_output
    import capo_amplifygen3.types.resource_arn
    import capo_amplifygen3.types.resource_configuration
    import capo_amplifygen3.types.restore_branch_request
    import capo_amplifygen3.types.restore_branch_response
    import capo_amplifygen3.types.resume_backend_request
    import capo_amplifygen3.types.resume_backend_response
    import capo_amplifygen3.types.revoke_api_key_request
    import capo_amplifygen3.types.revoke_api_key_response
    import capo_amplifygen3.types.rotate_identity_provider_secret_request
    import capo_amplifygen3.types.rotate_identity_provider_secret_response
    import capo_amplifygen3.types.routing
    import capo_amplifygen3.types.routing_config
    import capo_amplifygen3.types.security_group_id_list
    import capo_amplifygen3.types.source_upload_id
    import capo_amplifygen3.types.source_upload_summary
    import capo_amplifygen3.types.start_authorization_flow_request
    import capo_amplifygen3.types.start_authorization_flow_response
    import capo_amplifygen3.types.start_cache_revalidation_input
    import capo_amplifygen3.types.start_cache_revalidation_output
    import capo_amplifygen3.types.subnet_id_list
    import capo_amplifygen3.types.tag_key_list
    import capo_amplifygen3.types.tag_map
    import capo_amplifygen3.types.tag_resource_request
    import capo_amplifygen3.types.tag_resource_response
    import capo_amplifygen3.types.untag_resource_request
    import capo_amplifygen3.types.untag_resource_response
    import capo_amplifygen3.types.update_access_control_request
    import capo_amplifygen3.types.update_access_control_response
    import capo_amplifygen3.types.update_alias_routing_request
    import capo_amplifygen3.types.update_alias_routing_response
    import capo_amplifygen3.types.update_app_request
    import capo_amplifygen3.types.update_app_response
    import capo_amplifygen3.types.update_domain_association_request
    import capo_amplifygen3.types.update_domain_association_response
    import capo_amplifygen3.types.update_environment_request
    import capo_amplifygen3.types.update_environment_response
    import capo_amplifygen3.types.update_integration_configuration_request
    import capo_amplifygen3.types.update_integration_configuration_response
    import capo_amplifygen3.types.update_network_connector_request
    import capo_amplifygen3.types.update_network_connector_response
    import capo_amplifygen3.types.waf_log_config_request_list
    import capo_amplifygen3.types.zip_upload_request


class AsyncAmplifyGen3ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAmplifyGen3Client:
    """A client for the ``AmplifyGen3`` service.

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
        self._config = AsyncAmplifyGen3ClientConfig(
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
        self.app = AsyncApp(self)
        self.integration_configuration = AsyncIntegrationConfiguration(self)
        self.integration_connection = AsyncIntegrationConnection(self)
        self.network_connector = AsyncNetworkConnector(self)
        self.source_upload = AsyncSourceUpload(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAmplifyGen3ClientConfig = config_overrides or {}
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

    async def delete_git_connection(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> None:
        """<p>Deletes a Git connection, so that the service can no longer access repositories through it. This operation doesn't remove the app installation or authorization from your Git provider account. To remove them, use your Git provider's settings. If the connection doesn't exist, the operation succeeds and does nothing.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            owner (str): <p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_git_connection_request.DeleteGitConnectionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_amplifygen3._operations.omega.delete_git_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_git_connection.async_delete_git_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteGitConnection")
        )
        input_: capo_amplifygen3.types.delete_git_connection_request.DeleteGitConnectionRequest = {
            "provider": provider,
            "owner": owner,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_identity_provider_config(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_identity_provider_config_response.DeleteIdentityProviderConfigResponse":
        """<p>Deletes the identity provider configuration for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_identity_provider_config_request.DeleteIdentityProviderConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_identity_provider_config_response.DeleteIdentityProviderConfigResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_identity_provider_config

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_identity_provider_config.async_delete_identity_provider_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIdentityProviderConfig")
        )
        input_: capo_amplifygen3.types.delete_identity_provider_config_request.DeleteIdentityProviderConfigRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_access_control(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.disable_access_control_response.DisableAccessControlResponse":
        """<p>Disables access control for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.disable_access_control_request.DisableAccessControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.disable_access_control_response.DisableAccessControlResponse"
        ]:
            import capo_amplifygen3._operations.omega.disable_access_control

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.disable_access_control.async_disable_access_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableAccessControl")
        )
        input_: capo_amplifygen3.types.disable_access_control_request.DisableAccessControlRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_access_control(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        scope: Optional[
            "capo_amplifygen3.types.access_control_scope.AccessControlScope"
        ] = None,
        rule: Optional[
            "capo_amplifygen3.types.access_control_rule.AccessControlRule"
        ] = None,
        client_token: Optional[
            "capo_amplifygen3.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_amplifygen3.types.enable_access_control_response.EnableAccessControlResponse":
        """<p>Enables access control for an environment of a Gen 3 app so that only authorized users can access it.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            scope (capo_amplifygen3.types.access_control_scope.AccessControlScope, optional): <p>The scope that the access control configuration applies to.</p>
            rule (capo_amplifygen3.types.access_control_rule.AccessControlRule, optional): <p>The rule that determines which users are granted access.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.enable_access_control_request.EnableAccessControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.enable_access_control_response.EnableAccessControlResponse"
        ]:
            import capo_amplifygen3._operations.omega.enable_access_control

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.enable_access_control.async_enable_access_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableAccessControl")
        )
        input_: capo_amplifygen3.types.enable_access_control_request.EnableAccessControlRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
        if scope is not None:
            input_["scope"] = scope
        if rule is not None:
            input_["rule"] = rule
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_access_control(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_access_control_response.GetAccessControlResponse":
        """<p>Retrieves the access control configuration for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_access_control_request.GetAccessControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_access_control_response.GetAccessControlResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_access_control

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_access_control.async_get_access_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccessControl")
        )
        input_: capo_amplifygen3.types.get_access_control_request.GetAccessControlRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_api_key(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_api_key_response.GetApiKeyResponse":
        """<p>Returns an API key for a branch, including the key value. The key value is a credential. Store it securely and don't log it.</p>

        Args:
            branch_arn (str): <p>The Amazon Resource Name (ARN) of the branch that the API key belongs to.</p>
            api_key_id (str): <p>The ID of the API key to return.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_api_key_request.GetApiKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_api_key_response.GetApiKeyResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_api_key

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_api_key.async_get_api_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_api_key_response.GetApiKeyResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_api_key_response

            return capo_amplifygen3.types.get_api_key_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetApiKey", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.get_api_key_request.GetApiKeyRequest = {
            "branch_arn": branch_arn,
            "api_key_id": api_key_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_file(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        repository_path: "capo_amplifygen3.types.git_repository_path.GitRepositoryPath",
        file_path: "capo_amplifygen3.types.git_file_path.GitFilePath",
        branch: "capo_amplifygen3.types.git_branch_name.GitBranchName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        repository_name: Optional[
            "capo_amplifygen3.types.git_repository_name.GitRepositoryName"
        ] = None,
    ) -> "capo_amplifygen3.types.get_file_response.GetFileResponse":
        """<p>Gets the contents of a file from a repository branch. Files can be up to 1 MiB. The AWS Management Console uses this operation when you create an app from a repository. To view files in detail, use your Git provider.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            owner (str): <p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>
            repository_name (str, optional): <p>The name of the repository, which is the last segment of RepositoryPath.</p>
            repository_path (str): <p>The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.</p>
            file_path (str): <p>The path of the file, relative to the root of the repository, for example package.json.</p>
            branch (str): <p>The name of the branch to read from.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.git_connection_disconnected_exception.GitConnectionDisconnectedException: <p>The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_file_request.GetFileRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_file_response.GetFileResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_file

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_file.async_get_file(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFile")
        )
        input_: capo_amplifygen3.types.get_file_request.GetFileRequest = {
            "provider": provider,
            "owner": owner,
            "repository_path": repository_path,
            "file_path": file_path,
            "branch": branch,
        }
        if repository_name is not None:
            input_["repository_name"] = repository_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_folder(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        repository_path: "capo_amplifygen3.types.git_repository_path.GitRepositoryPath",
        folder_path: "capo_amplifygen3.types.git_file_path.GitFilePath",
        branch: "capo_amplifygen3.types.git_branch_name.GitBranchName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        repository_name: Optional[
            "capo_amplifygen3.types.git_repository_name.GitRepositoryName"
        ] = None,
    ) -> "capo_amplifygen3.types.get_folder_response.GetFolderResponse":
        """<p>Lists the files and subfolders directly inside a folder of a repository branch. The AWS Management Console uses this operation when you create an app from a repository. To browse a repository in detail, use your Git provider.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            owner (str): <p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>
            repository_name (str, optional): <p>The name of the repository, which is the last segment of RepositoryPath.</p>
            repository_path (str): <p>The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.</p>
            folder_path (str): <p>The path of the folder, relative to the root of the repository, for example src/app. To list the root of the repository, use /.</p>
            branch (str): <p>The name of the branch to read from.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.git_connection_disconnected_exception.GitConnectionDisconnectedException: <p>The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_folder_request.GetFolderRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_folder_response.GetFolderResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_folder

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_folder.async_get_folder(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFolder")
        )
        input_: capo_amplifygen3.types.get_folder_request.GetFolderRequest = {
            "provider": provider,
            "owner": owner,
            "repository_path": repository_path,
            "folder_path": folder_path,
            "branch": branch,
        }
        if repository_name is not None:
            input_["repository_name"] = repository_name

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_identity_provider_config(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_identity_provider_config_response.GetIdentityProviderConfigResponse":
        """<p>Retrieves the identity provider configuration for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_identity_provider_config_request.GetIdentityProviderConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_identity_provider_config_response.GetIdentityProviderConfigResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_identity_provider_config

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_identity_provider_config.async_get_identity_provider_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIdentityProviderConfig")
        )
        input_: capo_amplifygen3.types.get_identity_provider_config_request.GetIdentityProviderConfigRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_restore_window(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_restore_window_response.GetRestoreWindowResponse":
        """<p>Returns the point-in-time restore window for the production branch. The window is the range of times that you can specify in a RestoreBranch request. The latest restorable time advances continuously. If no restore window is available yet, for example because the production branch has no completed deployment, the response omits both times.</p>

        Args:
            branch_arn (str): <p>The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_restore_window_request.GetRestoreWindowRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_restore_window_response.GetRestoreWindowResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_restore_window

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_restore_window.async_get_restore_window(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRestoreWindow")
        )
        input_: capo_amplifygen3.types.get_restore_window_request.GetRestoreWindowRequest = {
            "branch_arn": branch_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_access_controls(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_access_controls_response.ListAccessControlsResponse":
        """<p>Returns a list of the access control configurations for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_access_controls_request.ListAccessControlsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_access_controls_response.ListAccessControlsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_access_controls

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_access_controls.async_list_access_controls(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAccessControls")
        )
        input_: capo_amplifygen3.types.list_access_controls_request.ListAccessControlsRequest = {
            "app_name": app_name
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

    async def iter_list_access_controls(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.access_control_summary.AccessControlSummary]":
        _token = next_token
        while True:
            _response = await self.list_access_controls(
                config_overrides=config_overrides,
                app_name=app_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("access_controls",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_api_keys(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        status: Optional["capo_amplifygen3.types.api_key_status.ApiKeyStatus"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_api_keys_response.ListApiKeysResponse":
        """<p>Returns a list of the API keys for a branch. The response includes only the metadata for each key, not the key value. To get the value of a key, use GetApiKey.</p>

        Args:
            branch_arn (str): <p>The Amazon Resource Name (ARN) of the branch to list the API keys for.</p>
            status (capo_amplifygen3.types.api_key_status.ApiKeyStatus, optional): <p>The status to filter by. If you specify a status, the response includes only the keys that have that status. If you omit this, the response includes keys in every status.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_api_keys_request.ListApiKeysRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_api_keys_response.ListApiKeysResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_api_keys

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_api_keys.async_list_api_keys(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApiKeys")
        )
        input_: capo_amplifygen3.types.list_api_keys_request.ListApiKeysRequest = {
            "branch_arn": branch_arn
        }
        if status is not None:
            input_["status"] = status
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

    async def iter_list_api_keys(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        status: Optional["capo_amplifygen3.types.api_key_status.ApiKeyStatus"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.api_key_summary.ApiKeySummary]":
        _token = next_token
        while True:
            _response = await self.list_api_keys(
                config_overrides=config_overrides,
                branch_arn=branch_arn,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("api_keys",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_domain_associations_for_account(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_domain_associations_for_account_response.ListDomainAssociationsForAccountResponse":
        """<p>Returns a list of the domain associations for all Gen 3 apps in the account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_domain_associations_for_account_request.ListDomainAssociationsForAccountRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_domain_associations_for_account_response.ListDomainAssociationsForAccountResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_domain_associations_for_account

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_domain_associations_for_account.async_list_domain_associations_for_account(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomainAssociationsForAccount")
        )
        input_: capo_amplifygen3.types.list_domain_associations_for_account_request.ListDomainAssociationsForAccountRequest = {}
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

    async def iter_list_domain_associations_for_account(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.domain_association_account_summary.DomainAssociationAccountSummary]":
        _token = next_token
        while True:
            _response = await self.list_domain_associations_for_account(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("domain_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_git_branches(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        repository_path: "capo_amplifygen3.types.git_repository_path.GitRepositoryPath",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        repository_name: Optional[
            "capo_amplifygen3.types.git_repository_name.GitRepositoryName"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_git_branches_response.ListGitBranchesResponse":
        """<p>Lists the branches of a repository. The AWS Management Console uses this operation to show the branches that you can choose from when you create an app.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            owner (str): <p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>
            repository_name (str, optional): <p>The name of the repository, which is the last segment of RepositoryPath.</p>
            repository_path (str): <p>The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. To get this value, call ListRepositories.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.git_connection_disconnected_exception.GitConnectionDisconnectedException: <p>The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_git_branches_request.ListGitBranchesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_git_branches_response.ListGitBranchesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_git_branches

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_git_branches.async_list_git_branches(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListGitBranches")
        )
        input_: capo_amplifygen3.types.list_git_branches_request.ListGitBranchesRequest = {
            "provider": provider,
            "owner": owner,
            "repository_path": repository_path,
        }
        if repository_name is not None:
            input_["repository_name"] = repository_name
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

    async def iter_list_git_branches(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        repository_path: "capo_amplifygen3.types.git_repository_path.GitRepositoryPath",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        repository_name: Optional[
            "capo_amplifygen3.types.git_repository_name.GitRepositoryName"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.git_branch_summary.GitBranchSummary]":
        _token = next_token
        while True:
            _response = await self.list_git_branches(
                config_overrides=config_overrides,
                provider=provider,
                owner=owner,
                repository_name=repository_name,
                repository_path=repository_path,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("branches",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_git_connections(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_git_connections_response.ListGitConnectionsResponse":
        """<p>Lists the GitHub and GitLab accounts that are connected to your AWS account in this Region.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_git_connections_request.ListGitConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_git_connections_response.ListGitConnectionsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_git_connections

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_git_connections.async_list_git_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListGitConnections")
        )
        input_: capo_amplifygen3.types.list_git_connections_request.ListGitConnectionsRequest = {}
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

    async def iter_list_git_connections(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.git_connection_summary.GitConnectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_git_connections(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("git_connections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_integration_types(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_types_response.ListIntegrationTypesResponse":
        """<p>Returns a list of the available integrations.</p>

        Args:
            max_results (int, optional): <p>The maximum number of integration types to return in one page.</p>
            next_token (str, optional): <p>A pagination token returned from a previous request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_integration_types_request.ListIntegrationTypesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_integration_types_response.ListIntegrationTypesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_types

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_integration_types.async_list_integration_types(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIntegrationTypes")
        )
        input_: capo_amplifygen3.types.list_integration_types_request.ListIntegrationTypesRequest = {}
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

    async def iter_list_integration_types(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.integration_type.IntegrationType]":
        _token = next_token
        while True:
            _response = await self.list_integration_types(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("integration_types",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_plan_violations(
        self,
        *,
        target_plan: "capo_amplifygen3.types.plan_tier.PlanTier",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse":
        """<p>List the violations preventing an account to change flat rate plans. An empty list means the account already fits the target plan. If you allow the ListPlanViolations permission for your account, any requestor can see all project names that violate a downgrade from all Regions.</p>

        Args:
            target_plan (capo_amplifygen3.types.plan_tier.PlanTier): <p>The plan to check the account's resources against.</p>
            max_results (int, optional): <p>The maximum number of violations to return in one page.</p>
            next_token (str, optional): <p>A pagination token returned from a previous request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_plan_violations_request.ListPlanViolationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_plan_violations_response.ListPlanViolationsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_plan_violations

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_plan_violations.async_list_plan_violations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPlanViolations")
        )
        input_: capo_amplifygen3.types.list_plan_violations_request.ListPlanViolationsRequest = {
            "target_plan": target_plan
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

    async def iter_list_plan_violations(
        self,
        *,
        target_plan: "capo_amplifygen3.types.plan_tier.PlanTier",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.plan_violation.PlanViolation]":
        _token = next_token
        while True:
            _response = await self.list_plan_violations(
                config_overrides=config_overrides,
                target_plan=target_plan,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("violations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_repositories(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_repositories_response.ListRepositoriesResponse":
        """<p>Lists the repositories that a Git connection can access. For GitHub, these are the repositories that you granted to the app installation. For GitLab, these are the projects that you're a member of, with the most recently active first. The AWS Management Console uses this operation to show the repositories that you can choose from when you create an app.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            owner (str): <p>The account that the Git connection is for. The value depends on the provider:</p> <ul> <li> <p>For GitHub, specify the user or organization name.</p> </li> <li> <p>For GitLab, specify the user name.</p> </li> </ul> <p>To get this value, call ListGitConnections.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.git_connection_disconnected_exception.GitConnectionDisconnectedException: <p>The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_repositories_request.ListRepositoriesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_repositories_response.ListRepositoriesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_repositories

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_repositories.async_list_repositories(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRepositories")
        )
        input_: capo_amplifygen3.types.list_repositories_request.ListRepositoriesRequest = {
            "provider": provider,
            "owner": owner,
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

    async def iter_list_repositories(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        owner: "capo_amplifygen3.types.git_owner_name.GitOwnerName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.repository_summary.RepositorySummary]":
        _token = next_token
        while True:
            _response = await self.list_repositories(
                config_overrides=config_overrides,
                provider=provider,
                owner=owner,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("repositories",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Returns the tags for an Amplify resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to list the tags for.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_amplifygen3.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_identity_provider_config(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        identity_provider_name: "capo_amplifygen3.types.identity_provider_name.IdentityProviderName",
        identity_provider_config: "capo_amplifygen3.types.identity_provider_config_request.IdentityProviderConfigRequest",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        client_token: Optional[
            "capo_amplifygen3.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_amplifygen3.types.put_identity_provider_config_response.PutIdentityProviderConfigResponse":
        """<p>Updates the identity provider configuration for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            identity_provider_name (str): <p>The name of the identity provider.</p>
            identity_provider_config (capo_amplifygen3.types.identity_provider_config_request.IdentityProviderConfigRequest): <p>The identity provider configuration.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.put_identity_provider_config_request.PutIdentityProviderConfigRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.put_identity_provider_config_response.PutIdentityProviderConfigResponse"
        ]:
            import capo_amplifygen3._operations.omega.put_identity_provider_config

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.put_identity_provider_config.async_put_identity_provider_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.put_identity_provider_config_request.PutIdentityProviderConfigRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.put_identity_provider_config_request

            return capo_amplifygen3.types.put_identity_provider_config_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutIdentityProviderConfig", redact_input=_redact_input),
        )
        input_: capo_amplifygen3.types.put_identity_provider_config_request.PutIdentityProviderConfigRequest = {
            "app_name": app_name,
            "identity_provider_name": identity_provider_name,
            "identity_provider_config": identity_provider_config,
        }
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reset_cache(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId",
        cache_tags: "capo_amplifygen3.types.cache_tag_list.CacheTagList",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.reset_cache_output.ResetCacheOutput":
        """<p>Removes cached content for a deployment of an environment by cache tag.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            deployment_id (str): <p>The ID of the deployment.</p>
            cache_tags (list[str]): <p>The cache tags that identify the content to remove.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.reset_cache_input.ResetCacheInput]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.reset_cache_output.ResetCacheOutput"
        ]:
            import capo_amplifygen3._operations.omega.reset_cache

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.reset_cache.async_reset_cache(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ResetCache")
        )
        input_: capo_amplifygen3.types.reset_cache_input.ResetCacheInput = {
            "app_name": app_name,
            "environment_name": environment_name,
            "deployment_id": deployment_id,
            "cache_tags": cache_tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def restore_branch(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        restore_to_time: datetime.datetime,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.restore_branch_response.RestoreBranchResponse":
        """<p>Restores the data of the production branch to a point in time in a new branch of the Production environment. The production branch isn't changed, and no deployment uses the new branch. The name of the new branch is production- followed by the restore time in seconds since the epoch. The restore runs asynchronously. To connect to the new branch, call GetBranch with the returned branch ARN until it returns a DatabaseConnection. When you no longer need the branch, delete it with DeleteBranch. A request to restore to the same time as an earlier request returns the branch that the earlier request created.</p>

        Args:
            branch_arn (str): <p>The Amazon Resource Name (ARN) of the production branch of the Production environment. Other branches can't be restored.</p>
            restore_to_time (datetime.datetime): <p>The point in time to restore the production branch to. The time must be within the window that GetRestoreWindow returns and can't be in the future. Fractions of a second are ignored.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.restore_branch_request.RestoreBranchRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.restore_branch_response.RestoreBranchResponse"
        ]:
            import capo_amplifygen3._operations.omega.restore_branch

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.restore_branch.async_restore_branch(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RestoreBranch")
        )
        input_: capo_amplifygen3.types.restore_branch_request.RestoreBranchRequest = {
            "branch_arn": branch_arn,
            "restore_to_time": restore_to_time,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_api_key(
        self,
        *,
        branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn",
        api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.revoke_api_key_response.RevokeApiKeyResponse":
        """<p>Revokes an API key for a branch. A revoked key has a status of INACTIVE and is rejected. You can't reactivate a revoked key, and Amplify doesn't create a replacement key. Revoking a key that is already revoked succeeds and leaves the key INACTIVE.</p>

        Args:
            branch_arn (str): <p>The Amazon Resource Name (ARN) of the branch that the API key belongs to.</p>
            api_key_id (str): <p>The ID of the API key to revoke.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.revoke_api_key_request.RevokeApiKeyRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.revoke_api_key_response.RevokeApiKeyResponse"
        ]:
            import capo_amplifygen3._operations.omega.revoke_api_key

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.revoke_api_key.async_revoke_api_key(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokeApiKey")
        )
        input_: capo_amplifygen3.types.revoke_api_key_request.RevokeApiKeyRequest = {
            "branch_arn": branch_arn,
            "api_key_id": api_key_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def rotate_identity_provider_secret(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        client_secret: "capo_amplifygen3.types.oidc_client_secret.OidcClientSecret",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.rotate_identity_provider_secret_response.RotateIdentityProviderSecretResponse":
        """<p>Rotates the client secret for the identity provider configuration of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            client_secret (str): <p>The new client secret for the identity provider.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.rotate_identity_provider_secret_request.RotateIdentityProviderSecretRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.rotate_identity_provider_secret_response.RotateIdentityProviderSecretResponse"
        ]:
            import capo_amplifygen3._operations.omega.rotate_identity_provider_secret

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.rotate_identity_provider_secret.async_rotate_identity_provider_secret(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.rotate_identity_provider_secret_request.RotateIdentityProviderSecretRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.rotate_identity_provider_secret_request

            return capo_amplifygen3.types.rotate_identity_provider_secret_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "RotateIdentityProviderSecret", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.rotate_identity_provider_secret_request.RotateIdentityProviderSecretRequest = {
            "app_name": app_name,
            "client_secret": client_secret,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_authorization_flow(
        self,
        *,
        provider: "capo_amplifygen3.types.git_provider.GitProvider",
        redirect_url: str,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.start_authorization_flow_response.StartAuthorizationFlowResponse":
        """<p>Starts connecting a GitHub or GitLab account to your AWS account. The returned URL opens the Git provider page where you sign in and grant access. The AWS Management Console uses this operation when you connect a Git provider account.</p>

        Args:
            provider (capo_amplifygen3.types.git_provider.GitProvider): <p>The Git provider.</p>
            redirect_url (str): <p>The AWS Management Console page to return to after authorization completes.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.start_authorization_flow_request.StartAuthorizationFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.start_authorization_flow_response.StartAuthorizationFlowResponse"
        ]:
            import capo_amplifygen3._operations.omega.start_authorization_flow

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.start_authorization_flow.async_start_authorization_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAuthorizationFlow")
        )
        input_: capo_amplifygen3.types.start_authorization_flow_request.StartAuthorizationFlowRequest = {
            "provider": provider,
            "redirect_url": redirect_url,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_cache_revalidation(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId",
        cache_tags: "capo_amplifygen3.types.cache_tag_list.CacheTagList",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        expiration_period_seconds: Optional[
            "capo_amplifygen3.types.expiration_period_seconds.ExpirationPeriodSeconds"
        ] = None,
    ) -> "capo_amplifygen3.types.start_cache_revalidation_output.StartCacheRevalidationOutput":
        """<p>Revalidates cached content for a deployment of an environment by cache tag.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            deployment_id (str): <p>The ID of the deployment.</p>
            cache_tags (list[str]): <p>The cache tags that identify the content to revalidate.</p>
            expiration_period_seconds (int, optional): <p>The period, in seconds, after which the revalidated content expires.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.start_cache_revalidation_input.StartCacheRevalidationInput]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.start_cache_revalidation_output.StartCacheRevalidationOutput"
        ]:
            import capo_amplifygen3._operations.omega.start_cache_revalidation

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.start_cache_revalidation.async_start_cache_revalidation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartCacheRevalidation")
        )
        input_: capo_amplifygen3.types.start_cache_revalidation_input.StartCacheRevalidationInput = {
            "app_name": app_name,
            "environment_name": environment_name,
            "deployment_id": deployment_id,
            "cache_tags": cache_tags,
        }
        if expiration_period_seconds is not None:
            input_["expiration_period_seconds"] = expiration_period_seconds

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
        resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn",
        tags: "capo_amplifygen3.types.tag_map.TagMap",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.tag_resource_response.TagResourceResponse":
        """<p>Adds tags to an Amplify resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to tag.</p>
            tags (dict[str, str]): <p>The tags to add to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_amplifygen3._operations.omega.tag_resource

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_amplifygen3.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn",
        tag_keys: "capo_amplifygen3.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from an Amplify resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to remove tags from.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove from the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_amplifygen3._operations.omega.untag_resource

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_amplifygen3.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_access_control(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        scope: Optional[
            "capo_amplifygen3.types.access_control_scope.AccessControlScope"
        ] = None,
        rule: Optional[
            "capo_amplifygen3.types.access_control_rule.AccessControlRule"
        ] = None,
        client_token: Optional[
            "capo_amplifygen3.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_amplifygen3.types.update_access_control_response.UpdateAccessControlResponse":
        """<p>Updates the access control configuration for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            scope (capo_amplifygen3.types.access_control_scope.AccessControlScope, optional): <p>The scope that the access control configuration applies to.</p>
            rule (capo_amplifygen3.types.access_control_rule.AccessControlRule, optional): <p>The rule that determines which users are granted access.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_access_control_request.UpdateAccessControlRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_access_control_response.UpdateAccessControlResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_access_control

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_access_control.async_update_access_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAccessControl")
        )
        input_: capo_amplifygen3.types.update_access_control_request.UpdateAccessControlRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
        if scope is not None:
            input_["scope"] = scope
        if rule is not None:
            input_["rule"] = rule
        if client_token is not None:
            input_["client_token"] = client_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_app_response.GetAppResponse":
        """<p>Retrieves a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_app_request.GetAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_app_response.GetAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_app.async_get_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetApp")
        )
        input_: capo_amplifygen3.types.get_app_request.GetAppRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
    ) -> "capo_amplifygen3.types.update_app_response.UpdateAppResponse":
        """<p>Updates a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_update_source_config_request.AppUpdateSourceConfigRequest, optional): <p>The source configuration for the app.</p>
            web (capo_amplifygen3.types.app_update_web_config_request.AppUpdateWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Specify this to add a backend to an app that doesn't have one. For an app that already has a backend, you can change only the migrations directory. Omit this to leave the backend unchanged.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_app_request.UpdateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_app_response.UpdateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_app.async_update_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApp")
        )
        input_: capo_amplifygen3.types.update_app_request.UpdateAppRequest = {
            "app_name": app_name
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_app_response.DeleteAppResponse":
        """<p>Deletes a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_app_request.DeleteAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_app_response.DeleteAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_app.async_delete_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteApp")
        )
        input_: capo_amplifygen3.types.delete_app_request.DeleteAppRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_apps(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_apps_response.ListAppsResponse":
        """<p>Returns a list of the existing Gen 3 apps.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_apps_request.ListAppsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_apps_response.ListAppsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_apps

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_apps.async_list_apps(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListApps")
        )
        input_: capo_amplifygen3.types.list_apps_request.ListAppsRequest = {}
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

    async def iter_list_apps(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.app_summary.AppSummary]":
        _token = next_token
        while True:
            _response = await self.list_apps(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("apps",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def accept_fork_pull_request_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        commit_sha: "capo_amplifygen3.types.commit_sha.CommitSha",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        pull_request_number: Optional[
            "capo_amplifygen3.types.pull_request_number.PullRequestNumber"
        ] = None,
    ) -> "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse":
        """<p>Accepts a deployment for a specific commit from a forked-repository pull request. Each commit must be accepted before it can be deployed to a preview environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            commit_sha (str): <p>The full commit SHA in the forked-repository pull request to accept.</p>
            pull_request_number (str, optional): <p>The number of the forked-repository pull request.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.accept_fork_pull_request_deployment_response.AcceptForkPullRequestDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.accept_fork_pull_request_deployment.async_accept_fork_pull_request_deployment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptForkPullRequestDeployment")
        )
        input_: capo_amplifygen3.types.accept_fork_pull_request_deployment_request.AcceptForkPullRequestDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "commit_sha": commit_sha,
        }
        if pull_request_number is not None:
            input_["pull_request_number"] = pull_request_number

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        default_environments_configuration: "capo_amplifygen3.types.default_environments_configuration.DefaultEnvironmentsConfiguration",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.app_backend_request.AppBackendRequest"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_app_response.CreateAppResponse":
        """<p>Creates a new Amplify Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            source_config (capo_amplifygen3.types.app_source_config_request.AppSourceConfigRequest, optional): <p>The source repository configuration for the app.</p>
            web (capo_amplifygen3.types.app_web_config_request.AppWebConfigRequest, optional): <p>The web hosting settings for the app.</p>
            backend (capo_amplifygen3.types.app_backend_request.AppBackendRequest, optional): <p>The backend settings for the app. Omit this for a frontend-only app.</p>
            default_environments_configuration (list[capo_amplifygen3.types.default_environment_configuration.DefaultEnvironmentConfiguration]): <p>The settings for the Production and Preview environments that Amplify creates for the app. Specify one entry for each environment.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_app_request.CreateAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_app_response.CreateAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_app.async_create_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateApp")
        )
        input_: capo_amplifygen3.types.create_app_request.CreateAppRequest = {
            "app_name": app_name,
            "default_environments_configuration": default_environments_configuration,
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_backend_from_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse":
        """<p>Removes the backend from an app. The app remains as a frontend-only app. The request returns after the backend is detached from the app, and the backend and its branches are deleted asynchronously. This permanently deletes the backend's data. If the app has no backend, the request succeeds.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_backend_from_app_response.DeleteBackendFromAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_backend_from_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_backend_from_app.async_delete_backend_from_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBackendFromApp")
        )
        input_: capo_amplifygen3.types.delete_backend_from_app_request.DeleteBackendFromAppRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_deployments_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse":
        """<p>Returns a list of the deployments for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_deployments_for_app_response.ListDeploymentsForAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_deployments_for_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_deployments_for_app.async_list_deployments_for_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDeploymentsForApp")
        )
        input_: capo_amplifygen3.types.list_deployments_for_app_request.ListDeploymentsForAppRequest = {
            "app_name": app_name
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

    async def iter_list_deployments_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.deployment_summary.DeploymentSummary]":
        _token = next_token
        while True:
            _response = await self.list_deployments_for_app(
                config_overrides=config_overrides,
                app_name=app_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("deployments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def resume_backend(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse":
        """<p>Resumes the paused backend of an app by restoring its database from a snapshot. The resume runs asynchronously. Call GetApp until the backend status is READY. You can resume only a backend that is PAUSED or PAUSING. For any other status, the request fails with a ConflictException. The operation isn't idempotent: repeating the request after the backend is RESUMING or READY fails with a ConflictException. A backend that was paused because a database reached its storage limit can't be resumed until the plan covers the size of the database or the database is deleted. A backend that used its plan's monthly allowance can't be resumed until the plan is upgraded or the allowance resets at the start of the next month (UTC). In both cases, the request fails with a ConflictException. If the account already has the maximum number of backends and the resume needs a new backend, the request fails with a ServiceQuotaExceededException.</p>

        Args:
            app_name (str): <p>The name of the app.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.resume_backend_response.ResumeBackendResponse"
        ]:
            import capo_amplifygen3._operations.omega.resume_backend

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.resume_backend.async_resume_backend(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ResumeBackend")
        )
        input_: capo_amplifygen3.types.resume_backend_request.ResumeBackendRequest = {
            "app_name": app_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_domain_association(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_domain_association_response.GetDomainAssociationResponse":
        """<p>Retrieves a domain association for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            domain_name (str): <p>The fully qualified domain name.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_domain_association_request.GetDomainAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_domain_association_response.GetDomainAssociationResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_domain_association

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_domain_association.async_get_domain_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDomainAssociation")
        )
        input_: capo_amplifygen3.types.get_domain_association_request.GetDomainAssociationRequest = {
            "app_name": app_name,
            "domain_name": domain_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_domain_association(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        routing: Optional["capo_amplifygen3.types.routing.Routing"] = None,
    ) -> "capo_amplifygen3.types.update_domain_association_response.UpdateDomainAssociationResponse":
        """<p>Updates a domain association for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            domain_name (str): <p>The fully qualified domain name.</p>
            routing (capo_amplifygen3.types.routing.Routing, optional): <p>The routing configuration for the domain.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_domain_association_request.UpdateDomainAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_domain_association_response.UpdateDomainAssociationResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_domain_association

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_domain_association.async_update_domain_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateDomainAssociation")
        )
        input_: capo_amplifygen3.types.update_domain_association_request.UpdateDomainAssociationRequest = {
            "app_name": app_name,
            "domain_name": domain_name,
        }
        if routing is not None:
            input_["routing"] = routing

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_domain_association(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_domain_association_response.DeleteDomainAssociationResponse":
        """<p>Deletes a domain association for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            domain_name (str): <p>The fully qualified domain name.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_domain_association_request.DeleteDomainAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_domain_association_response.DeleteDomainAssociationResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_domain_association

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_domain_association.async_delete_domain_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDomainAssociation")
        )
        input_: capo_amplifygen3.types.delete_domain_association_request.DeleteDomainAssociationRequest = {
            "app_name": app_name,
            "domain_name": domain_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_domain_associations_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_domain_associations_for_app_response.ListDomainAssociationsForAppResponse":
        """<p>Returns a list of the domain associations for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_domain_associations_for_app_request.ListDomainAssociationsForAppRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_domain_associations_for_app_response.ListDomainAssociationsForAppResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_domain_associations_for_app

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_domain_associations_for_app.async_list_domain_associations_for_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDomainAssociationsForApp")
        )
        input_: capo_amplifygen3.types.list_domain_associations_for_app_request.ListDomainAssociationsForAppRequest = {
            "app_name": app_name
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

    async def iter_list_domain_associations_for_app(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.domain_association_summary.DomainAssociationSummary]":
        _token = next_token
        while True:
            _response = await self.list_domain_associations_for_app(
                config_overrides=config_overrides,
                app_name=app_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("domain_associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_domain_association(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName",
        routing: "capo_amplifygen3.types.routing.Routing",
        dns_management_type: "capo_amplifygen3.types.dns_management_type.DnsManagementType",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_domain_association_response.CreateDomainAssociationResponse":
        """<p>Creates a domain association that connects a custom domain to a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            domain_name (str): <p>The fully qualified domain name.</p>
            routing (capo_amplifygen3.types.routing.Routing): <p>The routing configuration for the domain.</p>
            dns_management_type (capo_amplifygen3.types.dns_management_type.DnsManagementType): <p>How DNS records for the domain are managed.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_domain_association_request.CreateDomainAssociationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_domain_association_response.CreateDomainAssociationResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_domain_association

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_domain_association.async_create_domain_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDomainAssociation")
        )
        input_: capo_amplifygen3.types.create_domain_association_request.CreateDomainAssociationRequest = {
            "app_name": app_name,
            "domain_name": domain_name,
            "routing": routing,
            "dns_management_type": dns_management_type,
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

    async def get_domain_connect_url(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        callback_url: Optional[
            "capo_amplifygen3.types.domain_connect_callback_url.DomainConnectCallbackUrl"
        ] = None,
    ) -> "capo_amplifygen3.types.get_domain_connect_url_response.GetDomainConnectUrlResponse":
        """<p>Retrieves a signed URL you can use to configure DNS for a custom domain through a supported registrar.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            domain_name (str): <p>The domain name.</p>
            callback_url (str, optional): <p>The URL to return to after the registrar setup completes.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_domain_connect_url_request.GetDomainConnectUrlRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_domain_connect_url_response.GetDomainConnectUrlResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_domain_connect_url

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_domain_connect_url.async_get_domain_connect_url(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetDomainConnectUrl")
        )
        input_: capo_amplifygen3.types.get_domain_connect_url_request.GetDomainConnectUrlRequest = {
            "app_name": app_name,
            "domain_name": domain_name,
        }
        if callback_url is not None:
            input_["callback_url"] = callback_url

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_environment_response.GetEnvironmentResponse":
        """<p>Retrieves an environment for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_environment_request.GetEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_environment_response.GetEnvironmentResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_environment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_environment.async_get_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnvironment")
        )
        input_: capo_amplifygen3.types.get_environment_request.GetEnvironmentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        environment_role_arn: Optional[
            "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn"
        ] = None,
        environment_role_permission_mode: Optional[
            "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
        ] = None,
        source_config: Optional[
            "capo_amplifygen3.types.environment_update_source_config_request.EnvironmentUpdateSourceConfigRequest"
        ] = None,
        waf_log_configs: Optional[
            "capo_amplifygen3.types.waf_log_config_request_list.WafLogConfigRequestList"
        ] = None,
        gradual_rollout_config: Optional[
            "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
        ] = None,
        web: Optional[
            "capo_amplifygen3.types.environment_update_web_config_request.EnvironmentUpdateWebConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.environment_update_backend_request.EnvironmentUpdateBackendRequest"
        ] = None,
        network_config: Optional[
            "capo_amplifygen3.types.environment_update_network_config_request.EnvironmentUpdateNetworkConfigRequest"
        ] = None,
    ) -> "capo_amplifygen3.types.update_environment_response.UpdateEnvironmentResponse":
        """<p>Updates an environment for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            environment_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>
            environment_role_permission_mode (capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode, optional): <p>The permission mode for the environment's IAM role.</p>
            source_config (capo_amplifygen3.types.environment_update_source_config_request.EnvironmentUpdateSourceConfigRequest, optional): <p>The source configuration for the environment.</p>
            waf_log_configs (list[capo_amplifygen3.types.waf_log_config_request.WafLogConfigRequest], optional): <p>A list of the environment's AWS WAF log configurations.</p>
            gradual_rollout_config (capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig, optional): <p>The gradual rollout settings.</p>
            web (capo_amplifygen3.types.environment_update_web_config_request.EnvironmentUpdateWebConfigRequest, optional): <p>The web hosting settings for the environment.</p>
            backend (capo_amplifygen3.types.environment_update_backend_request.EnvironmentUpdateBackendRequest, optional): <p>The backend settings for the environment. You can specify Auth and Database only when the app has a backend. An app without a backend can specify this only to turn off backend log delivery. If you omit a member, that setting is unchanged.</p>
            network_config (capo_amplifygen3.types.environment_update_network_config_request.EnvironmentUpdateNetworkConfigRequest, optional): <p>The VPC network configuration for the environment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_environment_request.UpdateEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_environment_response.UpdateEnvironmentResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_environment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_environment.async_update_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEnvironment")
        )
        input_: capo_amplifygen3.types.update_environment_request.UpdateEnvironmentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
        if environment_role_arn is not None:
            input_["environment_role_arn"] = environment_role_arn
        if environment_role_permission_mode is not None:
            input_["environment_role_permission_mode"] = (
                environment_role_permission_mode
            )
        if source_config is not None:
            input_["source_config"] = source_config
        if waf_log_configs is not None:
            input_["waf_log_configs"] = waf_log_configs
        if gradual_rollout_config is not None:
            input_["gradual_rollout_config"] = gradual_rollout_config
        if web is not None:
            input_["web"] = web
        if backend is not None:
            input_["backend"] = backend
        if network_config is not None:
            input_["network_config"] = network_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_environment_response.DeleteEnvironmentResponse":
        """<p>Deletes an environment for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_environment_request.DeleteEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_environment_response.DeleteEnvironmentResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_environment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_environment.async_delete_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEnvironment")
        )
        input_: capo_amplifygen3.types.delete_environment_request.DeleteEnvironmentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_environments(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "capo_amplifygen3.types.list_environments_response.ListEnvironmentsResponse":
        """<p>Returns a list of the environments for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_environments_request.ListEnvironmentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_environments_response.ListEnvironmentsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_environments

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_environments.async_list_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnvironments")
        )
        input_: capo_amplifygen3.types.list_environments_request.ListEnvironmentsRequest = {
            "app_name": app_name
        }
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
        app_name: "capo_amplifygen3.types.app_name.AppName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.environment_summary.EnvironmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_environments(
                config_overrides=config_overrides,
                app_name=app_name,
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

    async def create_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        environment_role_arn: "capo_amplifygen3.types.environment_role_arn.EnvironmentRoleArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        environment_role_permission_mode: Optional[
            "capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode"
        ] = None,
        source_config: Optional[
            "capo_amplifygen3.types.environment_source_config_request.EnvironmentSourceConfigRequest"
        ] = None,
        gradual_rollout_config: Optional[
            "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
        web: Optional[
            "capo_amplifygen3.types.environment_web_config_request.EnvironmentWebConfigRequest"
        ] = None,
        network_config: Optional[
            "capo_amplifygen3.types.environment_network_config_request.EnvironmentNetworkConfigRequest"
        ] = None,
        backend: Optional[
            "capo_amplifygen3.types.environment_backend_config_request.EnvironmentBackendConfigRequest"
        ] = None,
    ) -> "capo_amplifygen3.types.create_environment_response.CreateEnvironmentResponse":
        """<p>Creates an environment for a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            environment_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role for the environment.</p>
            environment_role_permission_mode (capo_amplifygen3.types.environment_role_permission_mode.EnvironmentRolePermissionMode, optional): <p>The permission mode for the environment's IAM role.</p>
            source_config (capo_amplifygen3.types.environment_source_config_request.EnvironmentSourceConfigRequest, optional): <p>The source configuration for the environment.</p>
            gradual_rollout_config (capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig, optional): <p>The gradual rollout settings for the environment.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>
            web (capo_amplifygen3.types.environment_web_config_request.EnvironmentWebConfigRequest, optional): <p>The web hosting settings for the environment.</p>
            network_config (capo_amplifygen3.types.environment_network_config_request.EnvironmentNetworkConfigRequest, optional): <p>The VPC network configuration for the environment.</p>
            backend (capo_amplifygen3.types.environment_backend_config_request.EnvironmentBackendConfigRequest, optional): <p>The backend settings for the environment. You can specify this only when the app has a backend. If you omit this, the default authentication settings and the plan's default database settings are used.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_environment_request.CreateEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_environment_response.CreateEnvironmentResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_environment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_environment.async_create_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEnvironment")
        )
        input_: capo_amplifygen3.types.create_environment_request.CreateEnvironmentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "environment_role_arn": environment_role_arn,
        }
        if environment_role_permission_mode is not None:
            input_["environment_role_permission_mode"] = (
                environment_role_permission_mode
            )
        if source_config is not None:
            input_["source_config"] = source_config
        if gradual_rollout_config is not None:
            input_["gradual_rollout_config"] = gradual_rollout_config
        if tags is not None:
            input_["tags"] = tags
        if web is not None:
            input_["web"] = web
        if network_config is not None:
            input_["network_config"] = network_config
        if backend is not None:
            input_["backend"] = backend

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_environment_variables(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        keys: "capo_amplifygen3.types.environment_variable_key_list.EnvironmentVariableKeyList",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_environment_variables_response.DeleteEnvironmentVariablesResponse":
        """<p>Deletes environment variables for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            keys (list[str]): <p>The keys of the environment variables to delete.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_environment_variables_request.DeleteEnvironmentVariablesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_environment_variables_response.DeleteEnvironmentVariablesResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_environment_variables

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_environment_variables.async_delete_environment_variables(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEnvironmentVariables")
        )
        input_: capo_amplifygen3.types.delete_environment_variables_request.DeleteEnvironmentVariablesRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "keys": keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_deployments_for_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_deployments_for_environment_response.ListDeploymentsForEnvironmentResponse":
        """<p>Returns a list of the deployments for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_deployments_for_environment_request.ListDeploymentsForEnvironmentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_deployments_for_environment_response.ListDeploymentsForEnvironmentResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_deployments_for_environment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_deployments_for_environment.async_list_deployments_for_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDeploymentsForEnvironment")
        )
        input_: capo_amplifygen3.types.list_deployments_for_environment_request.ListDeploymentsForEnvironmentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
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

    async def iter_list_deployments_for_environment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.deployment_summary.DeploymentSummary]":
        _token = next_token
        while True:
            _response = await self.list_deployments_for_environment(
                config_overrides=config_overrides,
                app_name=app_name,
                environment_name=environment_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("deployments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_environment_variables(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_environment_variables_response.ListEnvironmentVariablesResponse":
        """<p>Returns a list of the environment variables for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_environment_variables_request.ListEnvironmentVariablesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_environment_variables_response.ListEnvironmentVariablesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_environment_variables

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_environment_variables.async_list_environment_variables(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.list_environment_variables_response.ListEnvironmentVariablesResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.list_environment_variables_response

            return capo_amplifygen3.types.list_environment_variables_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListEnvironmentVariables", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.list_environment_variables_request.ListEnvironmentVariablesRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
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

    async def iter_list_environment_variables(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.environment_variable_output.EnvironmentVariableOutput]":
        _token = next_token
        while True:
            _response = await self.list_environment_variables(
                config_overrides=config_overrides,
                app_name=app_name,
                environment_name=environment_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("environment_variables",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def put_environment_variables(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        environment_variables: "capo_amplifygen3.types.environment_variable_input_list.EnvironmentVariableInputList",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.put_environment_variables_response.PutEnvironmentVariablesResponse":
        """<p>Updates environment variables for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            environment_variables (list[capo_amplifygen3.types.environment_variable_input.EnvironmentVariableInput]): <p>The environment variables.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.put_environment_variables_request.PutEnvironmentVariablesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.put_environment_variables_response.PutEnvironmentVariablesResponse"
        ]:
            import capo_amplifygen3._operations.omega.put_environment_variables

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.put_environment_variables.async_put_environment_variables(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.put_environment_variables_request.PutEnvironmentVariablesRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.put_environment_variables_request

            return capo_amplifygen3.types.put_environment_variables_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutEnvironmentVariables", redact_input=_redact_input),
        )
        input_: capo_amplifygen3.types.put_environment_variables_request.PutEnvironmentVariablesRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "environment_variables": environment_variables,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_alias(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        alias_name: "capo_amplifygen3.types.alias_name.AliasName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_alias_response.GetAliasResponse":
        """<p>Retrieves an alias for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            alias_name (str): <p>The name of the alias.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_alias_request.GetAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_alias_response.GetAliasResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_alias

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_alias.async_get_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAlias")
        )
        input_: capo_amplifygen3.types.get_alias_request.GetAliasRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "alias_name": alias_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_alias_routing(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        alias_name: "capo_amplifygen3.types.alias_name.AliasName",
        routing_config: "capo_amplifygen3.types.routing_config.RoutingConfig",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        gradual_rollout_config: Optional[
            "capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig"
        ] = None,
    ) -> "capo_amplifygen3.types.update_alias_routing_response.UpdateAliasRoutingResponse":
        """<p>Updates the traffic routing for an alias of an environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            alias_name (str): <p>The name of the alias.</p>
            routing_config (list[capo_amplifygen3.types.routing_config_entry.RoutingConfigEntry]): <p>The traffic routing configuration to apply to the alias.</p>
            gradual_rollout_config (capo_amplifygen3.types.gradual_rollout_config.GradualRolloutConfig, optional): <p>The gradual rollout settings to apply to the alias.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_alias_routing_request.UpdateAliasRoutingRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_alias_routing_response.UpdateAliasRoutingResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_alias_routing

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_alias_routing.async_update_alias_routing(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAliasRouting")
        )
        input_: capo_amplifygen3.types.update_alias_routing_request.UpdateAliasRoutingRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "alias_name": alias_name,
            "routing_config": routing_config,
        }
        if gradual_rollout_config is not None:
            input_["gradual_rollout_config"] = gradual_rollout_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_alias(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        alias_name: "capo_amplifygen3.types.alias_name.AliasName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_alias_response.DeleteAliasResponse":
        """<p>Deletes an alias for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            alias_name (str): <p>The name of the alias.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_alias_request.DeleteAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_alias_response.DeleteAliasResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_alias

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_alias.async_delete_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAlias")
        )
        input_: capo_amplifygen3.types.delete_alias_request.DeleteAliasRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "alias_name": alias_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_aliases(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "capo_amplifygen3.types.list_aliases_response.ListAliasesResponse":
        """<p>Returns a list of the aliases for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_aliases_request.ListAliasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_aliases_response.ListAliasesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_aliases

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_aliases.async_list_aliases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAliases")
        )
        input_: capo_amplifygen3.types.list_aliases_request.ListAliasesRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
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

    async def iter_list_aliases(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.alias_summary.AliasSummary]":
        _token = next_token
        while True:
            _response = await self.list_aliases(
                config_overrides=config_overrides,
                app_name=app_name,
                environment_name=environment_name,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("aliases",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def cancel_gradual_rollout(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        alias_name: "capo_amplifygen3.types.alias_name.AliasName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.cancel_gradual_rollout_response.CancelGradualRolloutResponse":
        """<p>Cancels an in-progress gradual rollout for an alias of an environment and returns traffic to the previous deployment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            alias_name (str): <p>The name of the alias.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.cancel_gradual_rollout_request.CancelGradualRolloutRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.cancel_gradual_rollout_response.CancelGradualRolloutResponse"
        ]:
            import capo_amplifygen3._operations.omega.cancel_gradual_rollout

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.cancel_gradual_rollout.async_cancel_gradual_rollout(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelGradualRollout")
        )
        input_: capo_amplifygen3.types.cancel_gradual_rollout_request.CancelGradualRolloutRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "alias_name": alias_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_branch(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        branch_name: "capo_amplifygen3.types.branch_name.BranchName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_branch_response.GetBranchResponse":
        """<p>Returns information about a branch of an environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            branch_name (str): <p>The name of the branch.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_branch_request.GetBranchRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_branch_response.GetBranchResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_branch

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_branch.async_get_branch(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBranch")
        )
        input_: capo_amplifygen3.types.get_branch_request.GetBranchRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "branch_name": branch_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_branch(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        branch_name: "capo_amplifygen3.types.branch_name.BranchName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_branch_response.DeleteBranchResponse":
        """<p>Deletes a branch of an environment and its data. The deletion happens asynchronously. You can't delete the production branch. You can delete other branches even while deployments use them.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            branch_name (str): <p>The name of the branch to delete.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_branch_request.DeleteBranchRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_branch_response.DeleteBranchResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_branch

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_branch.async_delete_branch(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteBranch")
        )
        input_: capo_amplifygen3.types.delete_branch_request.DeleteBranchRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "branch_name": branch_name,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_branches(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "capo_amplifygen3.types.list_branches_response.ListBranchesResponse":
        """<p>Returns a list of the branches for an environment.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_branches_request.ListBranchesRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_branches_response.ListBranchesResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_branches

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_branches.async_list_branches(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBranches")
        )
        input_: capo_amplifygen3.types.list_branches_request.ListBranchesRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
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

    async def iter_list_branches(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.branch_summary.BranchSummary]":
        _token = next_token
        while True:
            _response = await self.list_branches(
                config_overrides=config_overrides,
                app_name=app_name,
                environment_name=environment_name,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("branches",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        source_config: Optional[
            "capo_amplifygen3.types.deployment_source_config_request.DeploymentSourceConfigRequest"
        ] = None,
        description: Optional["capo_amplifygen3.types.description.Description"] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
        branch_arn: Optional["capo_amplifygen3.types.branch_arn.BranchArn"] = None,
        publishable_key_action: Optional[
            "capo_amplifygen3.types.publishable_key_action.PublishableKeyAction"
        ] = None,
    ) -> "capo_amplifygen3.types.create_deployment_response.CreateDeploymentResponse":
        """<p>Creates a deployment for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            source_config (capo_amplifygen3.types.deployment_source_config_request.DeploymentSourceConfigRequest, optional): <p>The source to deploy.</p>
            description (str, optional): <p>The description of the deployment.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>
            branch_arn (str, optional): <p>The Amazon Resource Name (ARN) of the branch to deploy to. This applies only to an app with a backend. The branch must belong to the same app and environment. In the Production environment, it must be the production branch. If you omit this, Amplify chooses the branch and creates it if it doesn't exist.</p>
            publishable_key_action (capo_amplifygen3.types.publishable_key_action.PublishableKeyAction, optional): <p>Specifies what the deployment does with the branch's publishable key, for an app with a backend. CREATE_NEW creates a new key that this deployment and later deployments use. The previous key stays active until you revoke it with RevokeApiKey. REUSE, the default, uses the branch's current key.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.role_not_assumable_exception.RoleNotAssumableException: <p>The specified IAM role cannot be assumed. Verify the role and its trust policy, and try again.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_deployment_request.CreateDeploymentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_deployment_response.CreateDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_deployment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_deployment.async_create_deployment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateDeployment")
        )
        input_: capo_amplifygen3.types.create_deployment_request.CreateDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
        }
        if source_config is not None:
            input_["source_config"] = source_config
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if branch_arn is not None:
            input_["branch_arn"] = branch_arn
        if publishable_key_action is not None:
            input_["publishable_key_action"] = publishable_key_action

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_deployment_response.GetDeploymentResponse":
        """<p>Retrieves a deployment for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            deployment_id (str): <p>The ID of the deployment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_deployment_request.GetDeploymentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_deployment_response.GetDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_deployment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_deployment.async_get_deployment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_deployment_response.GetDeploymentResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_deployment_response

            return capo_amplifygen3.types.get_deployment_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetDeployment", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.get_deployment_request.GetDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "deployment_id": deployment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_deployment(
        self,
        *,
        app_name: "capo_amplifygen3.types.app_name.AppName",
        environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName",
        deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_deployment_response.DeleteDeploymentResponse":
        """<p>Deletes a deployment for an environment of a Gen 3 app.</p>

        Args:
            app_name (str): <p>The name of the app.</p>
            environment_name (str): <p>The name of the environment.</p>
            deployment_id (str): <p>The ID of the deployment.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_deployment_request.DeleteDeploymentRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_deployment_response.DeleteDeploymentResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_deployment

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_deployment.async_delete_deployment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDeployment")
        )
        input_: capo_amplifygen3.types.delete_deployment_request.DeleteDeploymentRequest = {
            "app_name": app_name,
            "environment_name": environment_name,
            "deployment_id": deployment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_integration_configuration(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        integration_type_id: "capo_amplifygen3.types.integration_type_id.IntegrationTypeId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
    ) -> "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse":
        """<p>Creates an integration configuration that makes an external resource available to app environments. Amplify Gen 3 handles IAM permissions and credential management automatically, so there are no role assumptions in your application code.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_integration_configuration_response.CreateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_integration_configuration.async_create_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_integration_configuration_request

            return capo_amplifygen3.types.create_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.create_integration_configuration_request.CreateIntegrationConfigurationRequest = {
            "integration_name": integration_name,
            "integration_type_id": integration_type_id,
        }
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if tags is not None:
            input_["tags"] = tags
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_integration_configuration(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse":
        """<p>Retrieves an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_integration_configuration.async_get_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_integration_configuration_response.GetIntegrationConfigurationResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_integration_configuration_response

            return capo_amplifygen3.types.get_integration_configuration_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetIntegrationConfiguration", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.get_integration_configuration_request.GetIntegrationConfigurationRequest = {
            "integration_name": integration_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_integration_configuration(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        integration_type_id: Optional[
            "capo_amplifygen3.types.integration_type_id.IntegrationTypeId"
        ] = None,
        resource_configuration: Optional[
            "capo_amplifygen3.types.resource_configuration.ResourceConfiguration"
        ] = None,
        environment_variables: Optional[
            "capo_amplifygen3.types.integration_environment_variable_input_list.IntegrationEnvironmentVariableInputList"
        ] = None,
        remove_environment_variable_keys: Optional[
            "capo_amplifygen3.types.integration_environment_variable_key_list.IntegrationEnvironmentVariableKeyList"
        ] = None,
    ) -> "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse":
        """<p>Updates an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>
            integration_type_id (str, optional): <p>The ID of the integration type.</p>
            resource_configuration (capo_amplifygen3.types.resource_configuration.ResourceConfiguration, optional): <p>The resource configuration for the integration.</p>
            environment_variables (list[capo_amplifygen3.types.integration_environment_variable_input.IntegrationEnvironmentVariableInput], optional): <p>The environment variables.</p>
            remove_environment_variable_keys (list[str], optional): <p>The keys of the environment variables to remove.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_integration_configuration_response.UpdateIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_integration_configuration.async_update_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.update_integration_configuration_request

            return capo_amplifygen3.types.update_integration_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateIntegrationConfiguration", redact_input=_redact_input
            ),
        )
        input_: capo_amplifygen3.types.update_integration_configuration_request.UpdateIntegrationConfigurationRequest = {
            "integration_name": integration_name
        }
        if integration_type_id is not None:
            input_["integration_type_id"] = integration_type_id
        if resource_configuration is not None:
            input_["resource_configuration"] = resource_configuration
        if environment_variables is not None:
            input_["environment_variables"] = environment_variables
        if remove_environment_variable_keys is not None:
            input_["remove_environment_variable_keys"] = (
                remove_environment_variable_keys
            )

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_integration_configuration(
        self,
        *,
        integration_name: "capo_amplifygen3.types.integration_name.IntegrationName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse":
        """<p>Deletes an integration configuration.</p>

        Args:
            integration_name (str): <p>The name of the integration.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_integration_configuration_response.DeleteIntegrationConfigurationResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_configuration

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_integration_configuration.async_delete_integration_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConfiguration")
        )
        input_: capo_amplifygen3.types.delete_integration_configuration_request.DeleteIntegrationConfigurationRequest = {
            "integration_name": integration_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_integration_configurations(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse":
        """<p>Returns a list of the integration configurations in the account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_configurations

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_integration_configurations.async_list_integration_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.list_integration_configurations_response.ListIntegrationConfigurationsResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.list_integration_configurations_response

            return capo_amplifygen3.types.list_integration_configurations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListIntegrationConfigurations", redact_output=_redact_output
            ),
        )
        input_: capo_amplifygen3.types.list_integration_configurations_request.ListIntegrationConfigurationsRequest = {}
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

    async def iter_list_integration_configurations(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.integration_configuration_summary.IntegrationConfigurationSummary]":
        _token = next_token
        while True:
            _response = await self.list_integration_configurations(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("integration_configurations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_integration_connection(
        self,
        *,
        integration_arn: "capo_amplifygen3.types.integration_arn.IntegrationArn",
        environment_arn: "capo_amplifygen3.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse":
        """<p>Creates a connection between an integration configuration and an environment.</p>

        Args:
            integration_arn (str): <p>The Amazon Resource Name (ARN) of the integration configuration to connect.</p>
            environment_arn (str): <p>The Amazon Resource Name (ARN) of the environment to connect the integration to.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_integration_connection_response.CreateIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_integration_connection.async_create_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateIntegrationConnection")
        )
        input_: capo_amplifygen3.types.create_integration_connection_request.CreateIntegrationConnectionRequest = {
            "integration_arn": integration_arn,
            "environment_arn": environment_arn,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_integration_connection(
        self,
        *,
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse":
        """<p>Retrieves an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_integration_connection_response.GetIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_integration_connection.async_get_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIntegrationConnection")
        )
        input_: capo_amplifygen3.types.get_integration_connection_request.GetIntegrationConnectionRequest = {
            "connection_id": connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_integration_connection(
        self,
        *,
        connection_id: "capo_amplifygen3.types.connection_id.ConnectionId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse":
        """<p>Deletes an integration connection.</p>

        Args:
            connection_id (str): <p>The ID of the integration connection.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_integration_connection_response.DeleteIntegrationConnectionResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_integration_connection

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_integration_connection.async_delete_integration_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteIntegrationConnection")
        )
        input_: capo_amplifygen3.types.delete_integration_connection_request.DeleteIntegrationConnectionRequest = {
            "connection_id": connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_integration_connections(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        integration_arn: Optional[
            "capo_amplifygen3.types.integration_arn.IntegrationArn"
        ] = None,
        environment_arn: Optional[
            "capo_amplifygen3.types.environment_arn.EnvironmentArn"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse":
        """<p>Returns a list of the integration connections.</p>

        Args:
            integration_arn (str, optional): <p>The Amazon Resource Name (ARN) of the integration.</p>
            environment_arn (str, optional): <p>The Amazon Resource Name (ARN) of the environment.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_integration_connections_response.ListIntegrationConnectionsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_integration_connections

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_integration_connections.async_list_integration_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIntegrationConnections")
        )
        input_: capo_amplifygen3.types.list_integration_connections_request.ListIntegrationConnectionsRequest = {}
        if integration_arn is not None:
            input_["integration_arn"] = integration_arn
        if environment_arn is not None:
            input_["environment_arn"] = environment_arn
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

    async def iter_list_integration_connections(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        integration_arn: Optional[
            "capo_amplifygen3.types.integration_arn.IntegrationArn"
        ] = None,
        environment_arn: Optional[
            "capo_amplifygen3.types.environment_arn.EnvironmentArn"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.integration_connection_summary.IntegrationConnectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_integration_connections(
                config_overrides=config_overrides,
                integration_arn=integration_arn,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("integration_connections",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse":
        """<p>Retrieves a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_network_connector_response.GetNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_network_connector.async_get_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_network_connector_request.GetNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        subnet_ids: Optional[
            "capo_amplifygen3.types.subnet_id_list.SubnetIdList"
        ] = None,
        security_group_ids: Optional[
            "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList"
        ] = None,
        network_connector_role_arn: Optional[
            "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn"
        ] = None,
    ) -> "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse":
        """<p>Updates a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str], optional): <p>The IDs of the subnets.</p>
            security_group_ids (list[str], optional): <p>The IDs of the security groups.</p>
            network_connector_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.update_network_connector_response.UpdateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.update_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.update_network_connector.async_update_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateNetworkConnector")
        )
        input_: capo_amplifygen3.types.update_network_connector_request.UpdateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
        }
        if subnet_ids is not None:
            input_["subnet_ids"] = subnet_ids
        if security_group_ids is not None:
            input_["security_group_ids"] = security_group_ids
        if network_connector_role_arn is not None:
            input_["network_connector_role_arn"] = network_connector_role_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse":
        """<p>Deletes a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.delete_network_connector_response.DeleteNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.delete_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_network_connector.async_delete_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteNetworkConnector")
        )
        input_: capo_amplifygen3.types.delete_network_connector_request.DeleteNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_network_connectors(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        status_filter: Optional[
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse":
        """<p>Returns a list of the network connectors.</p>

        Args:
            status_filter (capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus, optional): <p>Filters the results to network connectors with the specified status.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_network_connectors_response.ListNetworkConnectorsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_network_connectors

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_network_connectors.async_list_network_connectors(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListNetworkConnectors")
        )
        input_: capo_amplifygen3.types.list_network_connectors_request.ListNetworkConnectorsRequest = {}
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

    async def iter_list_network_connectors(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        status_filter: Optional[
            "capo_amplifygen3.types.network_connector_status.NetworkConnectorStatus"
        ] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.network_connector_summary.NetworkConnectorSummary]":
        _token = next_token
        while True:
            _response = await self.list_network_connectors(
                config_overrides=config_overrides,
                status_filter=status_filter,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("network_connectors",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        subnet_ids: "capo_amplifygen3.types.subnet_id_list.SubnetIdList",
        security_group_ids: "capo_amplifygen3.types.security_group_id_list.SecurityGroupIdList",
        network_connector_role_arn: "capo_amplifygen3.types.network_connector_role_arn.NetworkConnectorRoleArn",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        tags: Optional["capo_amplifygen3.types.tag_map.TagMap"] = None,
    ) -> "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse":
        """<p>Creates a network connector that provides a Gen 3 app with access to a virtual private cloud (VPC).</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            subnet_ids (list[str]): <p>The IDs of the subnets for the network connector. The network connector uses the virtual private cloud (VPC) that the subnets belong to.</p>
            security_group_ids (list[str]): <p>The IDs of the security groups for the network connector.</p>
            network_connector_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role for the network connector.</p>
            tags (dict[str, str], optional): <p>The tags to apply to the resource.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota for your account.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_network_connector_response.CreateNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_network_connector.async_create_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateNetworkConnector")
        )
        input_: capo_amplifygen3.types.create_network_connector_request.CreateNetworkConnectorRequest = {
            "network_connector_name": network_connector_name,
            "subnet_ids": subnet_ids,
            "security_group_ids": security_group_ids,
            "network_connector_role_arn": network_connector_role_arn,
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

    async def get_environments_for_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse":
        """<p>Returns a list of the environments that have a network connector.</p>

        Args:
            network_connector_name (str): <p>The name of the network connector.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_environments_for_network_connector_response.GetEnvironmentsForNetworkConnectorResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_environments_for_network_connector

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_environments_for_network_connector.async_get_environments_for_network_connector(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnvironmentsForNetworkConnector")
        )
        input_: capo_amplifygen3.types.get_environments_for_network_connector_request.GetEnvironmentsForNetworkConnectorRequest = {
            "network_connector_name": network_connector_name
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

    async def iter_get_environments_for_network_connector(
        self,
        *,
        network_connector_name: "capo_amplifygen3.types.network_connector_name.NetworkConnectorName",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.connector_reference_summary.ConnectorReferenceSummary]":
        _token = next_token
        while True:
            _response = await self.get_environments_for_network_connector(
                config_overrides=config_overrides,
                network_connector_name=network_connector_name,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("connector_references",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_source_upload(
        self,
        *,
        zip_upload: "capo_amplifygen3.types.zip_upload_request.ZipUploadRequest",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse":
        """<p>Creates a source upload and returns a presigned URL for uploading application source artifacts from .zip files.</p>

        Args:
            zip_upload (capo_amplifygen3.types.zip_upload_request.ZipUploadRequest): <p>The .zip file to upload as the source.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.create_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.create_source_upload.async_create_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.create_source_upload_response.CreateSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.create_source_upload_response

            return (
                capo_amplifygen3.types.create_source_upload_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.create_source_upload_request.CreateSourceUploadRequest = {
            "zip_upload": zip_upload
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_source_upload(
        self,
        *,
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse":
        """<p>Retrieves a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse"
        ]:
            import capo_amplifygen3._operations.omega.get_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.get_source_upload.async_get_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_amplifygen3.types.get_source_upload_response.GetSourceUploadResponse",
        ) -> dict[str, Any]:
            import capo_amplifygen3.types.get_source_upload_response

            return capo_amplifygen3.types.get_source_upload_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetSourceUpload", redact_output=_redact_output),
        )
        input_: capo_amplifygen3.types.get_source_upload_request.GetSourceUploadRequest = {
            "source_upload_id": source_upload_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_source_upload(
        self,
        *,
        source_upload_id: "capo_amplifygen3.types.source_upload_id.SourceUploadId",
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
    ) -> None:
        """<p>Deletes a source upload.</p>

        Args:
            source_upload_id (str): <p>The ID of the source upload.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_amplifygen3._operations.omega.delete_source_upload

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.delete_source_upload.async_delete_source_upload(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteSourceUpload")
        )
        input_: capo_amplifygen3.types.delete_source_upload_request.DeleteSourceUploadRequest = {
            "source_upload_id": source_upload_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_source_uploads(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> (
        "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
    ):
        """<p>Returns a list of the source uploads in the account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in a single response.</p>
            next_token (str, optional): <p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>

        Raises:
            capo_amplifygen3.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient permissions to perform this action.</p>
            capo_amplifygen3.errors.internal_server_exception.InternalServerException: <p>An internal error occurred. Retry the request.</p>
            capo_amplifygen3.errors.throttling_exception.ThrottlingException: <p>The request was denied because the request rate exceeds the allowed limit.</p>
            capo_amplifygen3.errors.validation_exception.ValidationException: <p>The request contains invalid parameters or is otherwise malformed.</p>
            capo_amplifygen3.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest]",
        ) -> AsyncOperationResponse[
            "capo_amplifygen3.types.list_source_uploads_response.ListSourceUploadsResponse"
        ]:
            import capo_amplifygen3._operations.omega.list_source_uploads

            (
                output,
                http_response,
            ) = await capo_amplifygen3._operations.omega.list_source_uploads.async_list_source_uploads(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListSourceUploads")
        )
        input_: capo_amplifygen3.types.list_source_uploads_request.ListSourceUploadsRequest = {}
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

    async def iter_list_source_uploads(
        self,
        *,
        config_overrides: Optional[AsyncAmplifyGen3ClientConfig] = None,
        max_results: Optional["capo_amplifygen3.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_amplifygen3.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_amplifygen3.types.source_upload_summary.SourceUploadSummary]":
        _token = next_token
        while True:
            _response = await self.list_source_uploads(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("source_uploads",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()
