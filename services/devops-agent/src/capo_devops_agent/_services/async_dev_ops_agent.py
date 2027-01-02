"""Generated from Smithy shape ``com.amazonaws.devopsagent#DevOpsAgent``."""

import datetime
import uuid
import warnings
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_devops_agent._auth._signers
import capo_devops_agent._auth._sigv4
from capo_devops_agent._auth._identity import Credentials
from capo_devops_agent._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_devops_agent._auth._zapros_handler import AuthMiddleware
from capo_devops_agent._pagination import resolve_path as _resolve_path
from capo_devops_agent._resources.dev_ops_agent.agent_space_resource import (
    AsyncAgentSpaceResource,
)
from capo_devops_agent._resources.dev_ops_agent.asset_resource import AsyncAssetResource
from capo_devops_agent._resources.dev_ops_agent.private_connection_resource import (
    AsyncPrivateConnectionResource,
)
from capo_devops_agent._resources.dev_ops_agent.service_resource import (
    AsyncServiceResource,
)
from capo_devops_agent._resources.dev_ops_agent.trigger_resource import (
    AsyncTriggerResource,
)
from capo_devops_agent._services._aws_config import aaws_config
from capo_devops_agent._services._pipeline import (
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
    awatch_event_stream,
)

if TYPE_CHECKING:
    import capo_devops_agent.types.agent_space
    import capo_devops_agent.types.agent_space_id
    import capo_devops_agent.types.agent_space_identifier
    import capo_devops_agent.types.agent_space_name
    import capo_devops_agent.types.agent_space_preferences
    import capo_devops_agent.types.approval_action_type
    import capo_devops_agent.types.approval_id
    import capo_devops_agent.types.approval_pattern
    import capo_devops_agent.types.approval_reason
    import capo_devops_agent.types.asset
    import capo_devops_agent.types.asset_content
    import capo_devops_agent.types.asset_file_body
    import capo_devops_agent.types.asset_file_path
    import capo_devops_agent.types.asset_file_summary
    import capo_devops_agent.types.asset_id_list
    import capo_devops_agent.types.asset_type
    import capo_devops_agent.types.asset_type_summary
    import capo_devops_agent.types.asset_version_metadata
    import capo_devops_agent.types.associate_service_input
    import capo_devops_agent.types.associate_service_output
    import capo_devops_agent.types.association
    import capo_devops_agent.types.association_capabilities
    import capo_devops_agent.types.association_id
    import capo_devops_agent.types.auth_flow
    import capo_devops_agent.types.aws_source_mode
    import capo_devops_agent.types.backlog_task_description
    import capo_devops_agent.types.backlog_task_title
    import capo_devops_agent.types.certificate_string
    import capo_devops_agent.types.chat_archive_status
    import capo_devops_agent.types.chat_execution_id
    import capo_devops_agent.types.create_agent_space_input
    import capo_devops_agent.types.create_agent_space_output
    import capo_devops_agent.types.create_asset_file_request
    import capo_devops_agent.types.create_asset_file_response
    import capo_devops_agent.types.create_asset_request
    import capo_devops_agent.types.create_asset_response
    import capo_devops_agent.types.create_backlog_task_request
    import capo_devops_agent.types.create_backlog_task_response
    import capo_devops_agent.types.create_chat_request
    import capo_devops_agent.types.create_chat_response
    import capo_devops_agent.types.create_private_connection_input
    import capo_devops_agent.types.create_private_connection_output
    import capo_devops_agent.types.create_trigger_request
    import capo_devops_agent.types.create_trigger_response
    import capo_devops_agent.types.delete_agent_space_input
    import capo_devops_agent.types.delete_agent_space_output
    import capo_devops_agent.types.delete_asset_file_request
    import capo_devops_agent.types.delete_asset_file_response
    import capo_devops_agent.types.delete_asset_request
    import capo_devops_agent.types.delete_asset_response
    import capo_devops_agent.types.delete_private_connection_input
    import capo_devops_agent.types.delete_private_connection_output
    import capo_devops_agent.types.delete_trigger_request
    import capo_devops_agent.types.delete_trigger_response
    import capo_devops_agent.types.deregister_service_input
    import capo_devops_agent.types.deregister_service_output
    import capo_devops_agent.types.describe_private_connection_input
    import capo_devops_agent.types.describe_private_connection_output
    import capo_devops_agent.types.description
    import capo_devops_agent.types.disable_operator_app_input
    import capo_devops_agent.types.disassociate_service_input
    import capo_devops_agent.types.disassociate_service_output
    import capo_devops_agent.types.enable_operator_app_input
    import capo_devops_agent.types.enable_operator_app_output
    import capo_devops_agent.types.execution
    import capo_devops_agent.types.get_account_usage_input
    import capo_devops_agent.types.get_account_usage_output
    import capo_devops_agent.types.get_agent_space_input
    import capo_devops_agent.types.get_agent_space_output
    import capo_devops_agent.types.get_asset_content_request
    import capo_devops_agent.types.get_asset_content_response
    import capo_devops_agent.types.get_asset_file_request
    import capo_devops_agent.types.get_asset_file_response
    import capo_devops_agent.types.get_asset_request
    import capo_devops_agent.types.get_asset_response
    import capo_devops_agent.types.get_association_input
    import capo_devops_agent.types.get_association_output
    import capo_devops_agent.types.get_backlog_task_request
    import capo_devops_agent.types.get_backlog_task_response
    import capo_devops_agent.types.get_chat_request
    import capo_devops_agent.types.get_chat_response
    import capo_devops_agent.types.get_operator_app_input
    import capo_devops_agent.types.get_operator_app_output
    import capo_devops_agent.types.get_recommendation_request
    import capo_devops_agent.types.get_recommendation_response
    import capo_devops_agent.types.get_service_input
    import capo_devops_agent.types.get_service_output
    import capo_devops_agent.types.get_trigger_request
    import capo_devops_agent.types.get_trigger_response
    import capo_devops_agent.types.goal
    import capo_devops_agent.types.goal_schedule_input
    import capo_devops_agent.types.goal_status
    import capo_devops_agent.types.goal_type
    import capo_devops_agent.types.idp_client_id
    import capo_devops_agent.types.idp_client_secret
    import capo_devops_agent.types.included_data
    import capo_devops_agent.types.journal_record
    import capo_devops_agent.types.kms_key_arn
    import capo_devops_agent.types.list_agent_spaces_input
    import capo_devops_agent.types.list_agent_spaces_output
    import capo_devops_agent.types.list_asset_files_request
    import capo_devops_agent.types.list_asset_files_response
    import capo_devops_agent.types.list_asset_types_request
    import capo_devops_agent.types.list_asset_types_response
    import capo_devops_agent.types.list_asset_versions_request
    import capo_devops_agent.types.list_asset_versions_response
    import capo_devops_agent.types.list_assets_request
    import capo_devops_agent.types.list_assets_response
    import capo_devops_agent.types.list_associations_input
    import capo_devops_agent.types.list_associations_output
    import capo_devops_agent.types.list_backlog_tasks_request
    import capo_devops_agent.types.list_backlog_tasks_response
    import capo_devops_agent.types.list_chats_request
    import capo_devops_agent.types.list_chats_response
    import capo_devops_agent.types.list_executions_request
    import capo_devops_agent.types.list_executions_response
    import capo_devops_agent.types.list_goals_request
    import capo_devops_agent.types.list_goals_response
    import capo_devops_agent.types.list_journal_records_request
    import capo_devops_agent.types.list_journal_records_response
    import capo_devops_agent.types.list_pending_messages_request
    import capo_devops_agent.types.list_pending_messages_response
    import capo_devops_agent.types.list_private_connections_input
    import capo_devops_agent.types.list_private_connections_output
    import capo_devops_agent.types.list_recommendations_request
    import capo_devops_agent.types.list_recommendations_response
    import capo_devops_agent.types.list_services_input
    import capo_devops_agent.types.list_services_output
    import capo_devops_agent.types.list_tags_for_resource_request
    import capo_devops_agent.types.list_tags_for_resource_response
    import capo_devops_agent.types.list_triggers_request
    import capo_devops_agent.types.list_triggers_response
    import capo_devops_agent.types.list_webhooks_input
    import capo_devops_agent.types.list_webhooks_output
    import capo_devops_agent.types.locale
    import capo_devops_agent.types.message_content
    import capo_devops_agent.types.next_token
    import capo_devops_agent.types.notification_policy
    import capo_devops_agent.types.order_type
    import capo_devops_agent.types.post_register_service_supported_service
    import capo_devops_agent.types.priority
    import capo_devops_agent.types.private_connection_mode
    import capo_devops_agent.types.private_connection_name
    import capo_devops_agent.types.recommendation_priority
    import capo_devops_agent.types.recommendation_status
    import capo_devops_agent.types.reference_input
    import capo_devops_agent.types.register_service_input
    import capo_devops_agent.types.register_service_output
    import capo_devops_agent.types.registered_service
    import capo_devops_agent.types.resource_id
    import capo_devops_agent.types.role_arn
    import capo_devops_agent.types.send_message_context
    import capo_devops_agent.types.send_message_request
    import capo_devops_agent.types.send_message_response
    import capo_devops_agent.types.service
    import capo_devops_agent.types.service_configuration
    import capo_devops_agent.types.service_details
    import capo_devops_agent.types.service_id
    import capo_devops_agent.types.service_name_input
    import capo_devops_agent.types.tag_key_list
    import capo_devops_agent.types.tag_resource_request
    import capo_devops_agent.types.tag_resource_response
    import capo_devops_agent.types.tags
    import capo_devops_agent.types.task
    import capo_devops_agent.types.task_filter
    import capo_devops_agent.types.task_sort_field
    import capo_devops_agent.types.task_sort_order
    import capo_devops_agent.types.task_status
    import capo_devops_agent.types.task_type
    import capo_devops_agent.types.trigger
    import capo_devops_agent.types.trigger_action
    import capo_devops_agent.types.trigger_condition
    import capo_devops_agent.types.trigger_status
    import capo_devops_agent.types.trigger_type
    import capo_devops_agent.types.untag_resource_request
    import capo_devops_agent.types.untag_resource_response
    import capo_devops_agent.types.update_agent_space_input
    import capo_devops_agent.types.update_agent_space_output
    import capo_devops_agent.types.update_approval_action_request
    import capo_devops_agent.types.update_approval_action_response
    import capo_devops_agent.types.update_asset_file_request
    import capo_devops_agent.types.update_asset_file_response
    import capo_devops_agent.types.update_asset_request
    import capo_devops_agent.types.update_asset_response
    import capo_devops_agent.types.update_association_input
    import capo_devops_agent.types.update_association_output
    import capo_devops_agent.types.update_backlog_task_request
    import capo_devops_agent.types.update_backlog_task_response
    import capo_devops_agent.types.update_chat_request
    import capo_devops_agent.types.update_chat_response
    import capo_devops_agent.types.update_goal_request
    import capo_devops_agent.types.update_goal_response
    import capo_devops_agent.types.update_operator_app_idp_config_input
    import capo_devops_agent.types.update_operator_app_idp_config_output
    import capo_devops_agent.types.update_private_connection_certificate_input
    import capo_devops_agent.types.update_private_connection_certificate_output
    import capo_devops_agent.types.update_recommendation_request
    import capo_devops_agent.types.update_recommendation_response
    import capo_devops_agent.types.update_trigger_request
    import capo_devops_agent.types.update_trigger_response
    import capo_devops_agent.types.user_type
    import capo_devops_agent.types.validate_aws_associations_input
    import capo_devops_agent.types.validate_aws_associations_output


class AsyncDevOpsAgentClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncDevOpsAgentClient:
    """A client for the ``DevOpsAgent`` service.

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
        self._config = AsyncDevOpsAgentClientConfig(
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
        self.agent_space_resource = AsyncAgentSpaceResource(self)
        self.asset_resource = AsyncAssetResource(self)
        self.private_connection_resource = AsyncPrivateConnectionResource(self)
        self.service_resource = AsyncServiceResource(self)
        self.trigger_resource = AsyncTriggerResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncDevOpsAgentClientConfig = config_overrides or {}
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

    async def create_asset(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_type: "capo_devops_agent.types.asset_type.AssetType",
        content: "capo_devops_agent.types.asset_content.AssetContent",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        metadata: Optional[object] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.create_asset_response.CreateAssetResponse":
        """<p>Creates a new asset in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space where the asset will be created</p>
            asset_type (str): <p>The type of asset to create</p>
            metadata (object, optional): <p>The metadata describing this asset</p>
            content (capo_devops_agent.types.asset_content.AssetContent): <p>The content for the asset. Provide a single file, a zip bundle, or a sourceUrl to import from an external source.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent asset creation</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_asset_request.CreateAssetRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_asset_response.CreateAssetResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_asset

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_asset.async_create_asset(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAsset")
        )
        input_: capo_devops_agent.types.create_asset_request.CreateAssetRequest = {
            "agent_space_id": agent_space_id,
            "asset_type": asset_type,
            "content": content,
        }
        if metadata is not None:
            input_["metadata"] = metadata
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

    async def create_asset_file(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        path: "capo_devops_agent.types.asset_file_path.AssetFilePath",
        content: "capo_devops_agent.types.asset_file_body.AssetFileBody",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        metadata: Optional[object] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.create_asset_file_response.CreateAssetFileResponse":
        """<p>Creates a file in an asset</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset to create the file in</p>
            path (str): <p>The path of the file within the asset</p>
            content (capo_devops_agent.types.asset_file_body.AssetFileBody): <p>The content of the file to create</p>
            metadata (object, optional): <p>Optional metadata describing this file</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent asset file creation</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_asset_file_request.CreateAssetFileRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_asset_file_response.CreateAssetFileResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_asset_file

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_asset_file.async_create_asset_file(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAssetFile")
        )
        input_: capo_devops_agent.types.create_asset_file_request.CreateAssetFileRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
            "path": path,
            "content": content,
        }
        if metadata is not None:
            input_["metadata"] = metadata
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

    async def create_backlog_task(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        task_type: "capo_devops_agent.types.task_type.TaskType",
        title: "capo_devops_agent.types.backlog_task_title.BacklogTaskTitle",
        priority: "capo_devops_agent.types.priority.Priority",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        reference: Optional[
            "capo_devops_agent.types.reference_input.ReferenceInput"
        ] = None,
        description: Optional[
            "capo_devops_agent.types.backlog_task_description.BacklogTaskDescription"
        ] = None,
        client_token: Optional[str] = None,
    ) -> (
        "capo_devops_agent.types.create_backlog_task_response.CreateBacklogTaskResponse"
    ):
        """<p>Creates a new backlog task in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space where the task will be created</p>
            reference (capo_devops_agent.types.reference_input.ReferenceInput, optional): <p>Optional reference information for the task</p>
            task_type (capo_devops_agent.types.task_type.TaskType): <p>The type of task being created</p>
            title (str): <p>The title of the backlog task</p>
            description (str, optional): <p>Optional detailed description of the task</p>
            priority (capo_devops_agent.types.priority.Priority): <p>The priority level of the task</p>
            client_token (str, optional): <p>Client-provided token for idempotent operations</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_backlog_task_request.CreateBacklogTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_backlog_task_response.CreateBacklogTaskResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_backlog_task

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_backlog_task.async_create_backlog_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateBacklogTask")
        )
        input_: capo_devops_agent.types.create_backlog_task_request.CreateBacklogTaskRequest = {
            "agent_space_id": agent_space_id,
            "task_type": task_type,
            "title": title,
            "priority": priority,
        }
        if reference is not None:
            input_["reference"] = reference
        if description is not None:
            input_["description"] = description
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

    async def create_chat(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        user_id: Optional["capo_devops_agent.types.resource_id.ResourceId"] = None,
        user_type: Optional["capo_devops_agent.types.user_type.UserType"] = None,
    ) -> "capo_devops_agent.types.create_chat_response.CreateChatResponse":
        """<p>Creates a new chat execution in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space where the chat will be created.</p>
            user_id (str, optional): <p>The user identifier for the chat. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session.</p>
            user_type (capo_devops_agent.types.user_type.UserType, optional): <p>The authentication type of the user</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_chat_request.CreateChatRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_chat_response.CreateChatResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_chat

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_chat.async_create_chat(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateChat")
        )
        input_: capo_devops_agent.types.create_chat_request.CreateChatRequest = {
            "agent_space_id": agent_space_id
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if user_type is not None:
            input_["user_type"] = user_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_trigger(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        type: "capo_devops_agent.types.trigger_type.TriggerType",
        condition: "capo_devops_agent.types.trigger_condition.TriggerCondition",
        action: "capo_devops_agent.types.trigger_action.TriggerAction",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.trigger_status.TriggerStatus"] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.create_trigger_response.CreateTriggerResponse":
        """<p>Creates a new Trigger in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space where the Trigger will be created</p>
            type (str): <p>How the new Trigger fires</p>
            condition (capo_devops_agent.types.trigger_condition.TriggerCondition): <p>The condition that fires the new Trigger</p>
            action (object): <p>The action the new Trigger performs when it fires</p>
            status (str, optional): <p>The initial status of the Trigger</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent Trigger creation</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_trigger_request.CreateTriggerRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_trigger_response.CreateTriggerResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_trigger

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_trigger.async_create_trigger(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateTrigger")
        )
        input_: capo_devops_agent.types.create_trigger_request.CreateTriggerRequest = {
            "agent_space_id": agent_space_id,
            "type": type,
            "condition": condition,
            "action": action,
        }
        if status is not None:
            input_["status"] = status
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

    async def delete_asset(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.delete_asset_response.DeleteAssetResponse":
        """<p>Deletes an asset and all its files from the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset to delete</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.delete_asset_request.DeleteAssetRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.delete_asset_response.DeleteAssetResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.delete_asset

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.delete_asset.async_delete_asset(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAsset")
        )
        input_: capo_devops_agent.types.delete_asset_request.DeleteAssetRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_asset_file(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        path: "capo_devops_agent.types.asset_file_path.AssetFilePath",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.delete_asset_file_response.DeleteAssetFileResponse":
        """<p>Deletes a file from an asset</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset containing the file</p>
            path (str): <p>The path of the file within the asset to delete</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.delete_asset_file_request.DeleteAssetFileRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.delete_asset_file_response.DeleteAssetFileResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.delete_asset_file

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.delete_asset_file.async_delete_asset_file(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAssetFile")
        )
        input_: capo_devops_agent.types.delete_asset_file_request.DeleteAssetFileRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
            "path": path,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_trigger(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        trigger_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.delete_trigger_response.DeleteTriggerResponse":
        """<p>Deletes a Trigger from the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the Trigger</p>
            trigger_id (str): <p>The unique identifier of the Trigger to delete</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.delete_trigger_request.DeleteTriggerRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.delete_trigger_response.DeleteTriggerResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.delete_trigger

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.delete_trigger.async_delete_trigger(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteTrigger")
        )
        input_: capo_devops_agent.types.delete_trigger_request.DeleteTriggerRequest = {
            "agent_space_id": agent_space_id,
            "trigger_id": trigger_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_usage(
        self, *, config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None
    ) -> "capo_devops_agent.types.get_account_usage_output.GetAccountUsageOutput":
        """<p>Retrieves monthly account usage metrics and limits for the AWS account.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_account_usage_input.GetAccountUsageInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_account_usage_output.GetAccountUsageOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_account_usage

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_account_usage.async_get_account_usage(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountUsage")
        )
        input_: capo_devops_agent.types.get_account_usage_input.GetAccountUsageInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_asset(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_version: Optional[int] = None,
    ) -> "capo_devops_agent.types.get_asset_response.GetAssetResponse":
        """<p>Gets an asset from the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset to retrieve</p>
            asset_version (int, optional): <p>The specific version of the asset to retrieve. If omitted, the latest version is returned.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_asset_request.GetAssetRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_asset_response.GetAssetResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_asset

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_asset.async_get_asset(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAsset")
        )
        input_: capo_devops_agent.types.get_asset_request.GetAssetRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
        }
        if asset_version is not None:
            input_["asset_version"] = asset_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_asset_content(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_version: Optional[int] = None,
    ) -> "capo_devops_agent.types.get_asset_content_response.GetAssetContentResponse":
        """<p>Gets an asset's content as a zip bundle</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset</p>
            asset_version (int, optional): <p>The specific asset version to export. If omitted, the latest version is returned.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_asset_content_request.GetAssetContentRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_asset_content_response.GetAssetContentResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_asset_content

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_asset_content.async_get_asset_content(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAssetContent")
        )
        input_: capo_devops_agent.types.get_asset_content_request.GetAssetContentRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
        }
        if asset_version is not None:
            input_["asset_version"] = asset_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_asset_file(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        path: "capo_devops_agent.types.asset_file_path.AssetFilePath",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_version: Optional[int] = None,
    ) -> "capo_devops_agent.types.get_asset_file_response.GetAssetFileResponse":
        """<p>Gets a file from an asset</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset containing the file</p>
            path (str): <p>The path of the file within the asset to retrieve</p>
            asset_version (int, optional): <p>The specific asset version to retrieve the file from. If omitted, the latest version is returned.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_asset_file_request.GetAssetFileRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_asset_file_response.GetAssetFileResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_asset_file

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_asset_file.async_get_asset_file(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAssetFile")
        )
        input_: capo_devops_agent.types.get_asset_file_request.GetAssetFileRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
            "path": path,
        }
        if asset_version is not None:
            input_["asset_version"] = asset_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_backlog_task(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        task_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_backlog_task_response.GetBacklogTaskResponse":
        """<p>Gets a backlog task for the specified agent space and task id</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the task</p>
            task_id (str): <p>The unique identifier of the task to retrieve</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_backlog_task_request.GetBacklogTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_backlog_task_response.GetBacklogTaskResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_backlog_task

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_backlog_task.async_get_backlog_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetBacklogTask")
        )
        input_: capo_devops_agent.types.get_backlog_task_request.GetBacklogTaskRequest = {
            "agent_space_id": agent_space_id,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_chat(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        execution_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_chat_response.GetChatResponse":
        """<p>Retrieves the details of a chat execution, including its execution ID, summary, timestamps, and archive status.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the agent space that contains the chat execution.</p>
            execution_id (str): <p>The unique identifier of the chat execution to retrieve.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_chat_request.GetChatRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_chat_response.GetChatResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_chat

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_chat.async_get_chat(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChat")
        )
        input_: capo_devops_agent.types.get_chat_request.GetChatRequest = {
            "agent_space_id": agent_space_id,
            "execution_id": execution_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_recommendation(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        recommendation_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        recommendation_version: Optional[int] = None,
    ) -> (
        "capo_devops_agent.types.get_recommendation_response.GetRecommendationResponse"
    ):
        """<p>Retrieves a specific recommendation by its ID</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the recommendation</p>
            recommendation_id (str): <p>The unique identifier for the recommendation to retrieve</p>
            recommendation_version (int, optional): <p>Specific version of the recommendation to retrieve. If not specified, returns the latest version.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_recommendation_request.GetRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_recommendation_response.GetRecommendationResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_recommendation

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_recommendation.async_get_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRecommendation")
        )
        input_: capo_devops_agent.types.get_recommendation_request.GetRecommendationRequest = {
            "agent_space_id": agent_space_id,
            "recommendation_id": recommendation_id,
        }
        if recommendation_version is not None:
            input_["recommendation_version"] = recommendation_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_trigger(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        trigger_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_trigger_response.GetTriggerResponse":
        """<p>Gets a Trigger from the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the Trigger</p>
            trigger_id (str): <p>The unique identifier of the Trigger to retrieve</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_trigger_request.GetTriggerRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_trigger_response.GetTriggerResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_trigger

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_trigger.async_get_trigger(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTrigger")
        )
        input_: capo_devops_agent.types.get_trigger_request.GetTriggerRequest = {
            "agent_space_id": agent_space_id,
            "trigger_id": trigger_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_asset_files(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_version: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_devops_agent.types.list_asset_files_response.ListAssetFilesResponse":
        """<p>Lists files in an asset</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset whose files to list</p>
            asset_version (int, optional): <p>The specific asset version to list files from. If omitted, files from the latest version are returned.</p>
            next_token (str, optional): <p>Pagination token from a previous response to retrieve the next page of results</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_asset_files_request.ListAssetFilesRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_asset_files_response.ListAssetFilesResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_asset_files

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_asset_files.async_list_asset_files(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssetFiles")
        )
        input_: capo_devops_agent.types.list_asset_files_request.ListAssetFilesRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
        }
        if asset_version is not None:
            input_["asset_version"] = asset_version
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

    async def iter_list_asset_files(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_version: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.asset_file_summary.AssetFileSummary]":
        _token = next_token
        while True:
            _response = await self.list_asset_files(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                asset_id=asset_id,
                asset_version=asset_version,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_assets(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_type: Optional["capo_devops_agent.types.asset_type.AssetType"] = None,
        updated_after: Optional[datetime.datetime] = None,
        updated_before: Optional[datetime.datetime] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_devops_agent.types.list_assets_response.ListAssetsResponse":
        """<p>Lists assets in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space to list assets from</p>
            asset_type (str, optional): <p>Filter results to only assets of this type</p>
            updated_after (datetime.datetime, optional): <p>Filter results to only assets updated after this timestamp</p>
            updated_before (datetime.datetime, optional): <p>Filter results to only assets updated before this timestamp</p>
            next_token (str, optional): <p>Pagination token from a previous response to retrieve the next page of results</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_assets_request.ListAssetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_assets_response.ListAssetsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_assets

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_assets.async_list_assets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssets")
        )
        input_: capo_devops_agent.types.list_assets_request.ListAssetsRequest = {
            "agent_space_id": agent_space_id
        }
        if asset_type is not None:
            input_["asset_type"] = asset_type
        if updated_after is not None:
            input_["updated_after"] = updated_after
        if updated_before is not None:
            input_["updated_before"] = updated_before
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

    async def iter_list_assets(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        asset_type: Optional["capo_devops_agent.types.asset_type.AssetType"] = None,
        updated_after: Optional[datetime.datetime] = None,
        updated_before: Optional[datetime.datetime] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.asset.Asset]":
        _token = next_token
        while True:
            _response = await self.list_assets(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                asset_type=asset_type,
                updated_after=updated_after,
                updated_before=updated_before,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_asset_types(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_devops_agent.types.list_asset_types_response.ListAssetTypesResponse":
        """<p>Lists the supported asset types</p>

        Args:
            next_token (str, optional): <p>Pagination token from a previous response to retrieve the next page of results</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_asset_types_request.ListAssetTypesRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_asset_types_response.ListAssetTypesResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_asset_types

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_asset_types.async_list_asset_types(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssetTypes")
        )
        input_: capo_devops_agent.types.list_asset_types_request.ListAssetTypesRequest = {}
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

    async def iter_list_asset_types(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.asset_type_summary.AssetTypeSummary]":
        _token = next_token
        while True:
            _response = await self.list_asset_types(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_asset_versions(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> (
        "capo_devops_agent.types.list_asset_versions_response.ListAssetVersionsResponse"
    ):
        """<p>Lists versions of an asset in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset whose versions to list</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response</p>
            next_token (str, optional): <p>Pagination token from a previous response to retrieve the next page of results</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_asset_versions_request.ListAssetVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_asset_versions_response.ListAssetVersionsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_asset_versions

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_asset_versions.async_list_asset_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssetVersions")
        )
        input_: capo_devops_agent.types.list_asset_versions_request.ListAssetVersionsRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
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

    async def iter_list_asset_versions(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.asset_version_metadata.AssetVersionMetadata]":
        _token = next_token
        while True:
            _response = await self.list_asset_versions(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                asset_id=asset_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_backlog_tasks(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        filter: Optional["capo_devops_agent.types.task_filter.TaskFilter"] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        sort_field: Optional[
            "capo_devops_agent.types.task_sort_field.TaskSortField"
        ] = None,
        order: Optional["capo_devops_agent.types.task_sort_order.TaskSortOrder"] = None,
    ) -> "capo_devops_agent.types.list_backlog_tasks_response.ListBacklogTasksResponse":
        """<p>Lists backlog tasks in the specified agent space with optional filtering and sorting</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the tasks</p>
            filter (capo_devops_agent.types.task_filter.TaskFilter, optional): <p>Filter criteria to apply when listing tasks Filtering restrictions: - Each filter field list is limited to a single value - Filtering by Priority and Status at the same time when not filtering by Type is not permitted - Timestamp filters (createdAfter, createdBefore) can be combined with other filters when not sorting by priority</p>
            limit (int, optional): <p>Maximum number of tasks to return in a single response (1-1000, default: 100)</p>
            next_token (str, optional): <p>Token for retrieving the next page of results</p>
            sort_field (capo_devops_agent.types.task_sort_field.TaskSortField, optional): <p>Field to sort by Sorting restrictions: - Only sorting on createdAt is supported when using priority or status filters alone. - Sorting by priority is not supported when using Timestamp filters (createdAfter, createdBefore)</p>
            order (capo_devops_agent.types.task_sort_order.TaskSortOrder, optional): <p>Sort order for the tasks based on sortField (default: DESC)</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_backlog_tasks_request.ListBacklogTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_backlog_tasks_response.ListBacklogTasksResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_backlog_tasks

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_backlog_tasks.async_list_backlog_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListBacklogTasks")
        )
        input_: capo_devops_agent.types.list_backlog_tasks_request.ListBacklogTasksRequest = {
            "agent_space_id": agent_space_id
        }
        if filter is not None:
            input_["filter"] = filter
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if sort_field is not None:
            input_["sort_field"] = sort_field
        if order is not None:
            input_["order"] = order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_backlog_tasks(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        filter: Optional["capo_devops_agent.types.task_filter.TaskFilter"] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        sort_field: Optional[
            "capo_devops_agent.types.task_sort_field.TaskSortField"
        ] = None,
        order: Optional["capo_devops_agent.types.task_sort_order.TaskSortOrder"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.task.Task]":
        _token = next_token
        while True:
            _response = await self.list_backlog_tasks(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                filter=filter,
                limit=limit,
                next_token=_token,
                sort_field=sort_field,
                order=order,
            )
            _page = _resolve_path(_response, ("tasks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_chats(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        user_id: Optional["capo_devops_agent.types.resource_id.ResourceId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        archive_status: Optional[
            "capo_devops_agent.types.chat_archive_status.ChatArchiveStatus"
        ] = None,
    ) -> "capo_devops_agent.types.list_chats_response.ListChatsResponse":
        """<p>Retrieves a paginated list of the user's recent chat executions</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space to list chats from.</p>
            user_id (str, optional): <p>The user identifier to list chats for. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session.</p>
            max_results (int, optional): <p>Maximum number of results to return</p>
            next_token (str, optional): <p>Token for pagination</p>
            archive_status (capo_devops_agent.types.chat_archive_status.ChatArchiveStatus, optional): <p>The archive status to filter by. Use this parameter to list only archived chat executions or only active ones.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_chats_request.ListChatsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_chats_response.ListChatsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_chats

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_chats.async_list_chats(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListChats")
        )
        input_: capo_devops_agent.types.list_chats_request.ListChatsRequest = {
            "agent_space_id": agent_space_id
        }
        if user_id is not None:
            input_["user_id"] = user_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if archive_status is not None:
            input_["archive_status"] = archive_status

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_executions(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        task_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "capo_devops_agent.types.list_executions_response.ListExecutionsResponse":
        """<p>List executions</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space</p>
            task_id (str): <p>The unique identifier of the task whose executions to retrieve</p>
            limit (int, optional): <p>Maximum number of executions to return</p>
            next_token (str, optional): <p>Token for pagination to retrieve the next set of results</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_executions_request.ListExecutionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_executions_response.ListExecutionsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_executions

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_executions.async_list_executions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListExecutions")
        )
        input_: capo_devops_agent.types.list_executions_request.ListExecutionsRequest = {
            "agent_space_id": agent_space_id,
            "task_id": task_id,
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

    async def iter_list_executions(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        task_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.execution.Execution]":
        _token = next_token
        while True:
            _response = await self.list_executions(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                task_id=task_id,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("executions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_goals(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.goal_status.GoalStatus"] = None,
        goal_type: Optional["capo_devops_agent.types.goal_type.GoalType"] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "capo_devops_agent.types.list_goals_response.ListGoalsResponse":
        """<p>Lists goals in the specified agent space with optional filtering</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space</p>
            status (capo_devops_agent.types.goal_status.GoalStatus, optional): <p>Filter goals by goal status</p>
            goal_type (capo_devops_agent.types.goal_type.GoalType, optional): <p>Filter goals by goal type</p>
            limit (int, optional): <p>Maximum number of goals to return</p>
            next_token (str, optional): <p>Pagination token for the next set of results</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_goals_request.ListGoalsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_goals_response.ListGoalsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_goals

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_goals.async_list_goals(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListGoals")
        )
        input_: capo_devops_agent.types.list_goals_request.ListGoalsRequest = {
            "agent_space_id": agent_space_id
        }
        if status is not None:
            input_["status"] = status
        if goal_type is not None:
            input_["goal_type"] = goal_type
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

    async def iter_list_goals(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.goal_status.GoalStatus"] = None,
        goal_type: Optional["capo_devops_agent.types.goal_type.GoalType"] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.goal.Goal]":
        _token = next_token
        while True:
            _response = await self.list_goals(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                status=status,
                goal_type=goal_type,
                limit=limit,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("goals",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_journal_records(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        execution_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        record_type: Optional[str] = None,
        order: Optional["capo_devops_agent.types.order_type.OrderType"] = None,
    ) -> "capo_devops_agent.types.list_journal_records_response.ListJournalRecordsResponse":
        """<p>List journal records for a specific execution</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the execution</p>
            execution_id (str): <p>The unique identifier of the execution whose journal records to retrieve</p>
            limit (int, optional): <p>Maximum number of records to return in a single response (1-100, default: 100)</p>
            next_token (str, optional): <p>Token for retrieving the next page of results</p>
            record_type (str, optional): <p>Filter records by type (empty string returns all types)</p>
            order (capo_devops_agent.types.order_type.OrderType, optional): <p>Sort order for the records based on timestamp (default: DESC)</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_journal_records_request.ListJournalRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_journal_records_response.ListJournalRecordsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_journal_records

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_journal_records.async_list_journal_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListJournalRecords")
        )
        input_: capo_devops_agent.types.list_journal_records_request.ListJournalRecordsRequest = {
            "agent_space_id": agent_space_id,
            "execution_id": execution_id,
        }
        if limit is not None:
            input_["limit"] = limit
        if next_token is not None:
            input_["next_token"] = next_token
        if record_type is not None:
            input_["record_type"] = record_type
        if order is not None:
            input_["order"] = order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_journal_records(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        execution_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        record_type: Optional[str] = None,
        order: Optional["capo_devops_agent.types.order_type.OrderType"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.journal_record.JournalRecord]":
        _token = next_token
        while True:
            _response = await self.list_journal_records(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                execution_id=execution_id,
                limit=limit,
                next_token=_token,
                record_type=record_type,
                order=order,
            )
            _page = _resolve_path(_response, ("records",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_pending_messages(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        execution_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.list_pending_messages_response.ListPendingMessagesResponse":
        """<p>List pending messages for a specific execution.</p>

        Args:
            execution_id (str): <p>The unique identifier of the execution whose journal records to retrieve</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_pending_messages_request.ListPendingMessagesRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_pending_messages_response.ListPendingMessagesResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_pending_messages

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_pending_messages.async_list_pending_messages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPendingMessages")
        )
        input_: capo_devops_agent.types.list_pending_messages_request.ListPendingMessagesRequest = {
            "agent_space_id": agent_space_id,
            "execution_id": execution_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_recommendations(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        task_id: Optional["capo_devops_agent.types.resource_id.ResourceId"] = None,
        goal_id: Optional["capo_devops_agent.types.resource_id.ResourceId"] = None,
        status: Optional[
            "capo_devops_agent.types.recommendation_status.RecommendationStatus"
        ] = None,
        priority: Optional[
            "capo_devops_agent.types.recommendation_priority.RecommendationPriority"
        ] = None,
        limit: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
    ) -> "capo_devops_agent.types.list_recommendations_response.ListRecommendationsResponse":
        """<p>Lists recommendations for the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the recommendations</p>
            task_id (str, optional): <p>Optional task ID to filter recommendations by specific task</p>
            goal_id (str, optional): <p>Optional goal ID to filter recommendations by specific goal</p>
            status (capo_devops_agent.types.recommendation_status.RecommendationStatus, optional): <p>Optional status to filter recommendations by their current status</p>
            priority (capo_devops_agent.types.recommendation_priority.RecommendationPriority, optional): <p>Optional priority to filter recommendations by priority level</p>
            limit (int, optional): <p>Maximum number of recommendations to return in a single response</p>
            next_token (str, optional): <p>Token for retrieving the next page of results</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_recommendations_request.ListRecommendationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_recommendations_response.ListRecommendationsResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_recommendations

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_recommendations.async_list_recommendations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRecommendations")
        )
        input_: capo_devops_agent.types.list_recommendations_request.ListRecommendationsRequest = {
            "agent_space_id": agent_space_id
        }
        if task_id is not None:
            input_["task_id"] = task_id
        if goal_id is not None:
            input_["goal_id"] = goal_id
        if status is not None:
            input_["status"] = status
        if priority is not None:
            input_["priority"] = priority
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: str,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists tags for the specified AWS Ops Agent resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_devops_agent.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_triggers(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.trigger_status.TriggerStatus"] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "capo_devops_agent.types.list_triggers_response.ListTriggersResponse":
        """<p>Lists Triggers in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space whose Triggers should be listed</p>
            status (str, optional): <p>Filter results to Triggers in this status</p>
            next_token (str, optional): <p>Pagination token from a previous response to retrieve the next page of results</p>
            max_results (int, optional): <p>The maximum number of results to return in a single response</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_triggers_request.ListTriggersRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_triggers_response.ListTriggersResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_triggers

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_triggers.async_list_triggers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTriggers")
        )
        input_: capo_devops_agent.types.list_triggers_request.ListTriggersRequest = {
            "agent_space_id": agent_space_id
        }
        if status is not None:
            input_["status"] = status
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

    async def iter_list_triggers(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.trigger_status.TriggerStatus"] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        max_results: Optional[int] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.trigger.Trigger]":
        _token = next_token
        while True:
            _response = await self.list_triggers(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                status=status,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    @asynccontextmanager
    async def send_message(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        execution_id: "capo_devops_agent.types.chat_execution_id.ChatExecutionId",
        content: "capo_devops_agent.types.message_content.MessageContent",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        context: Optional[
            "capo_devops_agent.types.send_message_context.SendMessageContext"
        ] = None,
        user_id: Optional["capo_devops_agent.types.resource_id.ResourceId"] = None,
        asset_ids: Optional["capo_devops_agent.types.asset_id_list.AssetIdList"] = None,
        model_tier: Optional[str] = None,
    ) -> "AsyncGenerator[capo_devops_agent.types.send_message_response.SendMessageResponse]":
        """<p>Sends a chat message and streams the response for the specified agent space execution</p>

        Args:
            agent_space_id (str): <p>The agent space identifier</p>
            execution_id (str): <p>The execution identifier for the chat session</p>
            content (str): <p>The user message content</p>
            context (capo_devops_agent.types.send_message_context.SendMessageContext, optional): <p>Optional context for the message</p>
            user_id (str, optional): <p>User identifier. This field is deprecated and will be ignored — the service resolves user identity from the authenticated session.</p>
            asset_ids (list[str], optional): <p>Optional list of asset identifiers to attach to the message</p>
            model_tier (str, optional): <p>Optional model tier selection. Valid values: smart, balanced, fast. Absent or unrecognized values default to balanced.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.send_message_request.SendMessageRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.send_message_response.SendMessageResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.send_message

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.send_message.async_send_message(
                req.options, req.input
            )
            awatch_event_stream(output, "events", req.options)
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.send_message_response.SendMessageResponse",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.send_message_response

            return capo_devops_agent.types.send_message_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("SendMessage", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.send_message_request.SendMessageRequest = {
            "agent_space_id": agent_space_id,
            "execution_id": execution_id,
            "content": content,
        }
        if context is not None:
            input_["context"] = context
        if user_id is not None:
            input_["user_id"] = user_id
        if asset_ids is not None:
            input_["asset_ids"] = asset_ids
        if model_tier is not None:
            input_["model_tier"] = model_tier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def tag_resource(
        self,
        *,
        resource_arn: str,
        tags: "capo_devops_agent.types.tags.Tags",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.tag_resource_response.TagResourceResponse":
        """<p>Adds or overwrites tags for the specified AWS Ops Agent resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to tag.</p>
            tags (dict[str, str]): <p>Tags to add to the resource.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.tag_resource

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_devops_agent.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: str,
        tag_keys: "capo_devops_agent.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from the specified AWS Ops Agent resource.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to untag.</p>
            tag_keys (list[str]): <p>Tag keys to remove.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.untag_resource

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_devops_agent.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_approval_action(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        approval_id: "capo_devops_agent.types.approval_id.ApprovalId",
        action: "capo_devops_agent.types.approval_action_type.ApprovalActionType",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        final_pattern: Optional[
            "capo_devops_agent.types.approval_pattern.ApprovalPattern"
        ] = None,
        reason: Optional[
            "capo_devops_agent.types.approval_reason.ApprovalReason"
        ] = None,
        ttl_seconds: Optional[int] = None,
        single_use: Optional[bool] = None,
    ) -> "capo_devops_agent.types.update_approval_action_response.UpdateApprovalActionResponse":
        """<p>Updates an approval request with the terminal decision (APPROVED or REJECTED). A single operation handles both verbs via the action enum.</p>

        Args:
            agent_space_id (str): <p>The agent space identifier — multi-tenant workspace scope. Bound from the request URI.</p>
            approval_id (str): <p>Identifier of the approval request being resolved. A UUID. Bound from the request URI.</p>
            action (capo_devops_agent.types.approval_action_type.ApprovalActionType): <p>The action to take on the approval request — APPROVED or REJECTED.</p>
            final_pattern (capo_devops_agent.types.approval_pattern.ApprovalPattern, optional): <p>The finalized pattern (tool + argumentPins) that scopes the approval. Required when `action` is APPROVED; must be absent when `action` is REJECTED. The pattern narrows, and must not widen, the invocation originally requested by the agent. This cross-field invariant is enforced by service-side validation.</p>
            reason (str, optional): <p>Optional free-text rationale for the decision. Permitted when `action` is REJECTED; ignored when `action` is APPROVED.</p>
            ttl_seconds (int, optional): <p>Approval lifetime in seconds, starting from when the decision is submitted. Required when `action` is APPROVED AND `singleUse` is false; must be absent when `action` is REJECTED or when `singleUse` is true (a single-use approval backs one executed action and the redemption window collapses). Cross-field invariants are enforced by service-side validation; the @range bound here is the operation-boundary check that always applies (a maximum of 4 hours).</p>
            single_use (bool, optional): <p>Whether the approved action backs a single executed tool call (true) or is reusable within ttlSeconds (false). Required when `action` is APPROVED; must be absent when `action` is REJECTED. When true, ttlSeconds must be absent (the redemption window collapses to the single use). When false, ttlSeconds is required and bounds the reuse window. Cross-field invariants are enforced by service-side validation.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_approval_action_request.UpdateApprovalActionRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_approval_action_response.UpdateApprovalActionResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_approval_action

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_approval_action.async_update_approval_action(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateApprovalAction")
        )
        input_: capo_devops_agent.types.update_approval_action_request.UpdateApprovalActionRequest = {
            "agent_space_id": agent_space_id,
            "approval_id": approval_id,
            "action": action,
        }
        if final_pattern is not None:
            input_["final_pattern"] = final_pattern
        if reason is not None:
            input_["reason"] = reason
        if ttl_seconds is not None:
            input_["ttl_seconds"] = ttl_seconds
        if single_use is not None:
            input_["single_use"] = single_use

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_asset(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        metadata: Optional[object] = None,
        content: Optional["capo_devops_agent.types.asset_content.AssetContent"] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_asset_response.UpdateAssetResponse":
        """<p>Updates an asset in the specified agent space</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset to update</p>
            metadata (object, optional): <p>Metadata fields to update. Only the fields present in this document are updated. Omitted fields retain their current values.</p>
            content (capo_devops_agent.types.asset_content.AssetContent, optional): <p>Optional content update. A single file adds or replaces one file; a zip replaces all files; a sourceUrl re-syncs from the original source.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent asset update</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_asset_request.UpdateAssetRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_asset_response.UpdateAssetResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_asset

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_asset.async_update_asset(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAsset")
        )
        input_: capo_devops_agent.types.update_asset_request.UpdateAssetRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
        }
        if metadata is not None:
            input_["metadata"] = metadata
        if content is not None:
            input_["content"] = content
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

    async def update_asset_file(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        asset_id: "capo_devops_agent.types.resource_id.ResourceId",
        path: "capo_devops_agent.types.asset_file_path.AssetFilePath",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        content: Optional[
            "capo_devops_agent.types.asset_file_body.AssetFileBody"
        ] = None,
        metadata: Optional[object] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_asset_file_response.UpdateAssetFileResponse":
        """<p>Updates a file in an asset</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the asset</p>
            asset_id (str): <p>The unique identifier of the asset containing the file</p>
            path (str): <p>The path of the file within the asset to update</p>
            content (capo_devops_agent.types.asset_file_body.AssetFileBody, optional): <p>Updated file content. If omitted, the existing content is unchanged.</p>
            metadata (object, optional): <p>Metadata fields to update. Only the fields present in this document are updated. Omitted fields retain their current values.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent asset file update</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_asset_file_request.UpdateAssetFileRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_asset_file_response.UpdateAssetFileResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_asset_file

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_asset_file.async_update_asset_file(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAssetFile")
        )
        input_: capo_devops_agent.types.update_asset_file_request.UpdateAssetFileRequest = {
            "agent_space_id": agent_space_id,
            "asset_id": asset_id,
            "path": path,
        }
        if content is not None:
            input_["content"] = content
        if metadata is not None:
            input_["metadata"] = metadata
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

    async def update_backlog_task(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        task_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        task_status: Optional["capo_devops_agent.types.task_status.TaskStatus"] = None,
        client_token: Optional[str] = None,
    ) -> (
        "capo_devops_agent.types.update_backlog_task_response.UpdateBacklogTaskResponse"
    ):
        """<p>Update an existing backlog task.</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the task</p>
            task_id (str): <p>The unique identifier of the task to update</p>
            task_status (capo_devops_agent.types.task_status.TaskStatus, optional): <p>Updated task status</p>
            client_token (str, optional): <p>Client-provided token for idempotent operations</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_backlog_task_request.UpdateBacklogTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_backlog_task_response.UpdateBacklogTaskResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_backlog_task

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_backlog_task.async_update_backlog_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateBacklogTask")
        )
        input_: capo_devops_agent.types.update_backlog_task_request.UpdateBacklogTaskRequest = {
            "agent_space_id": agent_space_id,
            "task_id": task_id,
        }
        if task_status is not None:
            input_["task_status"] = task_status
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

    async def update_chat(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        execution_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        summary: Optional[str] = None,
        archive_status: Optional[
            "capo_devops_agent.types.chat_archive_status.ChatArchiveStatus"
        ] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_chat_response.UpdateChatResponse":
        """<p>Updates a chat execution. You can use this operation to change the chat execution's summary or to archive or unarchive it.</p><p>Archiving a chat execution hides it from the default chat list. Unarchiving a chat execution restores it to the default chat list.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the agent space that contains the chat execution to update.</p>
            execution_id (str): <p>The unique identifier of the chat execution to update.</p>
            summary (str, optional): <p>The new summary to set for the chat execution.</p>
            archive_status (capo_devops_agent.types.chat_archive_status.ChatArchiveStatus, optional): <p>The archive status to set for the chat execution. Use this parameter to archive the chat execution, hiding it from the default chat list, or to unarchive it, restoring it to the default chat list.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_chat_request.UpdateChatRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_chat_response.UpdateChatResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_chat

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_chat.async_update_chat(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateChat")
        )
        input_: capo_devops_agent.types.update_chat_request.UpdateChatRequest = {
            "agent_space_id": agent_space_id,
            "execution_id": execution_id,
        }
        if summary is not None:
            input_["summary"] = summary
        if archive_status is not None:
            input_["archive_status"] = archive_status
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

    async def update_goal(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        goal_id: str,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        evaluation_schedule: Optional[
            "capo_devops_agent.types.goal_schedule_input.GoalScheduleInput"
        ] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_goal_response.UpdateGoalResponse":
        """<p>Update an existing goal</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the goal</p>
            goal_id (str): <p>The unique identifier of the goal to update</p>
            evaluation_schedule (capo_devops_agent.types.goal_schedule_input.GoalScheduleInput, optional): <p>Update goal schedule state</p>
            client_token (str, optional): <p>Client-provided token for idempotent operations</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_goal_request.UpdateGoalRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_goal_response.UpdateGoalResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_goal

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_goal.async_update_goal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateGoal")
        )
        input_: capo_devops_agent.types.update_goal_request.UpdateGoalRequest = {
            "agent_space_id": agent_space_id,
            "goal_id": goal_id,
        }
        if evaluation_schedule is not None:
            input_["evaluation_schedule"] = evaluation_schedule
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

    async def update_recommendation(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        recommendation_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional[
            "capo_devops_agent.types.recommendation_status.RecommendationStatus"
        ] = None,
        additional_context: Optional[str] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_recommendation_response.UpdateRecommendationResponse":
        """<p>Updates an existing recommendation with new content, status, or metadata</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the recommendation</p>
            recommendation_id (str): <p>The unique identifier for the recommendation to update</p>
            status (capo_devops_agent.types.recommendation_status.RecommendationStatus, optional): <p>Current status of the recommendation</p>
            additional_context (str, optional): <p>Additional context for recommendation</p>
            client_token (str, optional): <p>A unique token that ensures idempotency of the request</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_recommendation_request.UpdateRecommendationRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_recommendation_response.UpdateRecommendationResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_recommendation

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_recommendation.async_update_recommendation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateRecommendation")
        )
        input_: capo_devops_agent.types.update_recommendation_request.UpdateRecommendationRequest = {
            "agent_space_id": agent_space_id,
            "recommendation_id": recommendation_id,
        }
        if status is not None:
            input_["status"] = status
        if additional_context is not None:
            input_["additional_context"] = additional_context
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

    async def update_trigger(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_identifier.AgentSpaceIdentifier",
        trigger_id: "capo_devops_agent.types.resource_id.ResourceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        status: Optional["capo_devops_agent.types.trigger_status.TriggerStatus"] = None,
        client_token: Optional[str] = None,
    ) -> "capo_devops_agent.types.update_trigger_response.UpdateTriggerResponse":
        """<p>Updates the status of an existing Trigger</p>

        Args:
            agent_space_id (str): <p>The unique identifier for the agent space containing the Trigger</p>
            trigger_id (str): <p>The unique identifier of the Trigger to update</p>
            status (str, optional): <p>The new status for the Trigger</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier used for idempotent Trigger update</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_trigger_request.UpdateTriggerRequest]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_trigger_response.UpdateTriggerResponse"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_trigger

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_trigger.async_update_trigger(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateTrigger")
        )
        input_: capo_devops_agent.types.update_trigger_request.UpdateTriggerRequest = {
            "agent_space_id": agent_space_id,
            "trigger_id": trigger_id,
        }
        if status is not None:
            input_["status"] = status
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

    async def create_agent_space(
        self,
        *,
        name: "capo_devops_agent.types.agent_space_name.AgentSpaceName",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        description: Optional["capo_devops_agent.types.description.Description"] = None,
        locale: Optional["capo_devops_agent.types.locale.Locale"] = None,
        kms_key_arn: Optional["capo_devops_agent.types.kms_key_arn.KmsKeyArn"] = None,
        client_token: Optional[str] = None,
        tags: Optional["capo_devops_agent.types.tags.Tags"] = None,
        preferences: Optional[
            "capo_devops_agent.types.agent_space_preferences.AgentSpacePreferences"
        ] = None,
        aws_source_mode: Optional[
            "capo_devops_agent.types.aws_source_mode.AwsSourceMode"
        ] = None,
    ) -> "capo_devops_agent.types.create_agent_space_output.CreateAgentSpaceOutput":
        """<p>Creates a new AgentSpace with the specified name and description. Duplicate space names are allowed.</p>

        Args:
            name (str): <p>The name of the AgentSpace.</p>
            description (str, optional): <p>The description of the AgentSpace.</p>
            locale (str, optional): <p>The locale for the AgentSpace, which determines the language used in agent responses.</p>
            kms_key_arn (str, optional): <p>The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources.</p>
            client_token (str, optional): <p>Client-provided token to ensure request idempotency. When the same token is provided in subsequent calls, the same response is returned within a 8-hour window.</p>
            tags (dict[str, str], optional): <p>Tags to add to the AgentSpace at creation time.</p>
            preferences (dict[capo_devops_agent.types.agent_space_preference_key.AgentSpacePreferenceKey, bool], optional): <p>The preferences to configure on the agent space. Preferences not provided take their default values.</p>
            aws_source_mode (capo_devops_agent.types.aws_source_mode.AwsSourceMode, optional): <p>Specifies whether the AgentSpace's Amazon Web Services source configuration targets an individual Amazon Web Services account or an Amazon Web Services Organization.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_agent_space_input.CreateAgentSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_agent_space_output.CreateAgentSpaceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_agent_space

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_agent_space.async_create_agent_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.create_agent_space_input.CreateAgentSpaceInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.create_agent_space_input

            return capo_devops_agent.types.create_agent_space_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_devops_agent.types.create_agent_space_output.CreateAgentSpaceOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.create_agent_space_output

            return capo_devops_agent.types.create_agent_space_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAgentSpace",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_devops_agent.types.create_agent_space_input.CreateAgentSpaceInput = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if locale is not None:
            input_["locale"] = locale
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if tags is not None:
            input_["tags"] = tags
        if preferences is not None:
            input_["preferences"] = preferences
        if aws_source_mode is not None:
            input_["aws_source_mode"] = aws_source_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_space(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        included_data: Optional[
            "capo_devops_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "capo_devops_agent.types.get_agent_space_output.GetAgentSpaceOutput":
        """<p>Retrieves detailed information about a specific AgentSpace.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            included_data (capo_devops_agent.types.included_data.IncludedData, optional): <p>How much data to include in the response.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_agent_space_input.GetAgentSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_agent_space_output.GetAgentSpaceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_agent_space

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_agent_space.async_get_agent_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.get_agent_space_output.GetAgentSpaceOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.get_agent_space_output

            return capo_devops_agent.types.get_agent_space_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgentSpace", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.get_agent_space_input.GetAgentSpaceInput = {
            "agent_space_id": agent_space_id
        }
        if included_data is not None:
            input_["included_data"] = included_data

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_agent_space(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        name: Optional[
            "capo_devops_agent.types.agent_space_name.AgentSpaceName"
        ] = None,
        description: Optional["capo_devops_agent.types.description.Description"] = None,
        locale: Optional["capo_devops_agent.types.locale.Locale"] = None,
        preferences: Optional[
            "capo_devops_agent.types.agent_space_preferences.AgentSpacePreferences"
        ] = None,
        aws_source_mode: Optional[
            "capo_devops_agent.types.aws_source_mode.AwsSourceMode"
        ] = None,
    ) -> "capo_devops_agent.types.update_agent_space_output.UpdateAgentSpaceOutput":
        """<p>Updates the information of an existing AgentSpace.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            name (str, optional): <p>The updated name of the AgentSpace.</p>
            description (str, optional): <p>The updated description of the AgentSpace.</p>
            locale (str, optional): <p>The updated locale for the AgentSpace, which determines the language used in agent responses.</p>
            preferences (dict[capo_devops_agent.types.agent_space_preference_key.AgentSpacePreferenceKey, bool], optional): <p>The preferences to configure on the agent space. When provided, this replaces the full set of configured preferences; preferences not included revert to their default values. When omitted, the current preferences are left unchanged.</p>
            aws_source_mode (capo_devops_agent.types.aws_source_mode.AwsSourceMode, optional): <p>Specifies whether the AgentSpace's Amazon Web Services source configuration targets an individual Amazon Web Services account or an Amazon Web Services Organization. Use this parameter to switch an existing AgentSpace between source modes.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_agent_space_input.UpdateAgentSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_agent_space_output.UpdateAgentSpaceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_agent_space

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_agent_space.async_update_agent_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.update_agent_space_input.UpdateAgentSpaceInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.update_agent_space_input

            return capo_devops_agent.types.update_agent_space_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_devops_agent.types.update_agent_space_output.UpdateAgentSpaceOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.update_agent_space_output

            return capo_devops_agent.types.update_agent_space_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAgentSpace",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_devops_agent.types.update_agent_space_input.UpdateAgentSpaceInput = {
            "agent_space_id": agent_space_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if locale is not None:
            input_["locale"] = locale
        if preferences is not None:
            input_["preferences"] = preferences
        if aws_source_mode is not None:
            input_["aws_source_mode"] = aws_source_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent_space(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.delete_agent_space_output.DeleteAgentSpaceOutput":
        """<p>Deletes an AgentSpace. This operation is idempotent and returns a 204 No Content response on success.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.delete_agent_space_input.DeleteAgentSpaceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.delete_agent_space_output.DeleteAgentSpaceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.delete_agent_space

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.delete_agent_space.async_delete_agent_space(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentSpace")
        )
        input_: capo_devops_agent.types.delete_agent_space_input.DeleteAgentSpaceInput = {
            "agent_space_id": agent_space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_operator_app(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        auth_flow: Optional["capo_devops_agent.types.auth_flow.AuthFlow"] = None,
    ) -> None:
        """<p>Disable the Operator App for the specified AgentSpace</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            auth_flow (capo_devops_agent.types.auth_flow.AuthFlow, optional): <p>The authentication flow configured for the operator App. e.g. idc</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.identity_center_service_exception.IdentityCenterServiceException: <p>Calls to the customer Identity Center have failed</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.disable_operator_app_input.DisableOperatorAppInput]",
        ) -> AsyncOperationResponse[None]:
            import capo_devops_agent._operations.dev_ops_agent.disable_operator_app

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.disable_operator_app.async_disable_operator_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableOperatorApp")
        )
        input_: capo_devops_agent.types.disable_operator_app_input.DisableOperatorAppInput = {
            "agent_space_id": agent_space_id
        }
        if auth_flow is not None:
            input_["auth_flow"] = auth_flow

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_operator_app(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        auth_flow: "capo_devops_agent.types.auth_flow.AuthFlow",
        operator_app_role_arn: "capo_devops_agent.types.role_arn.RoleArn",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        idc_instance_arn: Optional[str] = None,
        issuer_url: Optional[str] = None,
        idp_client_id: Optional[
            "capo_devops_agent.types.idp_client_id.IdpClientId"
        ] = None,
        idp_client_secret: Optional[
            "capo_devops_agent.types.idp_client_secret.IdpClientSecret"
        ] = None,
        provider: Optional[str] = None,
    ) -> "capo_devops_agent.types.enable_operator_app_output.EnableOperatorAppOutput":
        """<p>Enable the Operator App to access the given AgentSpace</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            auth_flow (capo_devops_agent.types.auth_flow.AuthFlow): <p>The authentication flow configured for the operator App. e.g. iam or idc</p>
            operator_app_role_arn (str): <p>The IAM role end users assume to access AIDevOps APIs</p>
            idc_instance_arn (str, optional): <p>The IdC instance Arn used to create an IdC auth application</p>
            issuer_url (str, optional): <p>The OIDC issuer URL of the external Identity Provider</p>
            idp_client_id (str, optional): <p>The OIDC client ID for the IdP application</p>
            idp_client_secret (str, optional): <p>The OIDC client secret for the IdP application</p>
            provider (str, optional): <p>The Identity Provider name (e.g., Entra, Okta, Google)</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.identity_center_service_exception.IdentityCenterServiceException: <p>Calls to the customer Identity Center have failed</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.enable_operator_app_input.EnableOperatorAppInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.enable_operator_app_output.EnableOperatorAppOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.enable_operator_app

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.enable_operator_app.async_enable_operator_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.enable_operator_app_input.EnableOperatorAppInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.enable_operator_app_input

            return capo_devops_agent.types.enable_operator_app_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("EnableOperatorApp", redact_input=_redact_input),
        )
        input_: capo_devops_agent.types.enable_operator_app_input.EnableOperatorAppInput = {
            "agent_space_id": agent_space_id,
            "auth_flow": auth_flow,
            "operator_app_role_arn": operator_app_role_arn,
        }
        if idc_instance_arn is not None:
            input_["idc_instance_arn"] = idc_instance_arn
        if issuer_url is not None:
            input_["issuer_url"] = issuer_url
        if idp_client_id is not None:
            input_["idp_client_id"] = idp_client_id
        if idp_client_secret is not None:
            input_["idp_client_secret"] = idp_client_secret
        if provider is not None:
            input_["provider"] = provider

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_operator_app(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_operator_app_output.GetOperatorAppOutput":
        """<p>Get the full auth configuration of operator including any enabled auth flow</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_operator_app_input.GetOperatorAppInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_operator_app_output.GetOperatorAppOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_operator_app

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_operator_app.async_get_operator_app(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetOperatorApp")
        )
        input_: capo_devops_agent.types.get_operator_app_input.GetOperatorAppInput = {
            "agent_space_id": agent_space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_operator_app_idp_config(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        idp_client_secret: Optional[
            "capo_devops_agent.types.idp_client_secret.IdpClientSecret"
        ] = None,
    ) -> "capo_devops_agent.types.update_operator_app_idp_config_output.UpdateOperatorAppIdpConfigOutput":
        """<p>Update the external Identity Provider configuration for the Operator App</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            idp_client_secret (str, optional): <p>The OIDC client secret for the IdP application</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_operator_app_idp_config_input.UpdateOperatorAppIdpConfigInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_operator_app_idp_config_output.UpdateOperatorAppIdpConfigOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_operator_app_idp_config

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_operator_app_idp_config.async_update_operator_app_idp_config(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.update_operator_app_idp_config_input.UpdateOperatorAppIdpConfigInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.update_operator_app_idp_config_input

            return capo_devops_agent.types.update_operator_app_idp_config_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateOperatorAppIdpConfig", redact_input=_redact_input),
        )
        input_: capo_devops_agent.types.update_operator_app_idp_config_input.UpdateOperatorAppIdpConfigInput = {
            "agent_space_id": agent_space_id
        }
        if idp_client_secret is not None:
            input_["idp_client_secret"] = idp_client_secret

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_spaces(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        included_data: Optional[
            "capo_devops_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "capo_devops_agent.types.list_agent_spaces_output.ListAgentSpacesOutput":
        """<p>Lists all AgentSpaces with optional pagination.</p>

        Args:
            max_results (int, optional): <p>Maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>Token for the next page of results.</p>
            included_data (capo_devops_agent.types.included_data.IncludedData, optional): <p>How much data to include in the response.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_agent_spaces_input.ListAgentSpacesInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_agent_spaces_output.ListAgentSpacesOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_agent_spaces

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_agent_spaces.async_list_agent_spaces(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.list_agent_spaces_output.ListAgentSpacesOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.list_agent_spaces_output

            return capo_devops_agent.types.list_agent_spaces_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAgentSpaces", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.list_agent_spaces_input.ListAgentSpacesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if included_data is not None:
            input_["included_data"] = included_data

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_agent_spaces(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        included_data: Optional[
            "capo_devops_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.agent_space.AgentSpace]":
        _token = next_token
        while True:
            _response = await self.list_agent_spaces(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                included_data=included_data,
            )
            _page = _resolve_path(_response, ("agent_spaces",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_service(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        service_id: "capo_devops_agent.types.service_id.ServiceId",
        configuration: "capo_devops_agent.types.service_configuration.ServiceConfiguration",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        capabilities: Optional[
            "capo_devops_agent.types.association_capabilities.AssociationCapabilities"
        ] = None,
        notification_policy: Optional[
            "capo_devops_agent.types.notification_policy.NotificationPolicy"
        ] = None,
    ) -> "capo_devops_agent.types.associate_service_output.AssociateServiceOutput":
        """<p>Adds a specific service association to an AgentSpace. It overwrites the existing association of the same service. Returns 201 Created on success.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            service_id (str): <p>The unique identifier of the service.</p>
            configuration (capo_devops_agent.types.service_configuration.ServiceConfiguration): <p>The configuration that directs how AgentSpace interacts with the given service.</p>
            capabilities (dict[capo_devops_agent.types.capability_type.CapabilityType, capo_devops_agent.types.capability_configuration.CapabilityConfiguration], optional): <p>Enabled capabilities for this association.</p>
            notification_policy (capo_devops_agent.types.notification_policy.NotificationPolicy, optional): <p>The notification policy to set on the new association. If you omit it, the association receives every notification.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.associate_service_input.AssociateServiceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.associate_service_output.AssociateServiceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.associate_service

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.associate_service.async_associate_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.associate_service_input.AssociateServiceInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.associate_service_input

            return capo_devops_agent.types.associate_service_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_devops_agent.types.associate_service_output.AssociateServiceOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.associate_service_output

            return capo_devops_agent.types.associate_service_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AssociateService",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_devops_agent.types.associate_service_input.AssociateServiceInput = {
            "agent_space_id": agent_space_id,
            "service_id": service_id,
            "configuration": configuration,
        }
        if capabilities is not None:
            input_["capabilities"] = capabilities
        if notification_policy is not None:
            input_["notification_policy"] = notification_policy

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_association(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        association_id: "capo_devops_agent.types.association_id.AssociationId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_association_output.GetAssociationOutput":
        """<p>Retrieves given associations configured for a specific AgentSpace.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            association_id (str): <p>The unique identifier of the given association.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_association_input.GetAssociationInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_association_output.GetAssociationOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_association

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_association.async_get_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.get_association_output.GetAssociationOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.get_association_output

            return capo_devops_agent.types.get_association_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAssociation", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.get_association_input.GetAssociationInput = {
            "agent_space_id": agent_space_id,
            "association_id": association_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_association(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        association_id: "capo_devops_agent.types.association_id.AssociationId",
        configuration: "capo_devops_agent.types.service_configuration.ServiceConfiguration",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        capabilities: Optional[
            "capo_devops_agent.types.association_capabilities.AssociationCapabilities"
        ] = None,
        notification_policy: Optional[
            "capo_devops_agent.types.notification_policy.NotificationPolicy"
        ] = None,
    ) -> "capo_devops_agent.types.update_association_output.UpdateAssociationOutput":
        """<p>Partially updates the configuration of an existing service association for an AgentSpace. Present fields are fully replaced; absent fields are left unchanged. Returns 200 OK on success.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            association_id (str): <p>The unique identifier of the given association.</p>
            configuration (capo_devops_agent.types.service_configuration.ServiceConfiguration): <p>The configuration that directs how AgentSpace interacts with the given service. The entire configuration is replaced on update.</p>
            capabilities (dict[capo_devops_agent.types.capability_type.CapabilityType, capo_devops_agent.types.capability_configuration.CapabilityConfiguration], optional): <p>Enabled capabilities for this association.</p>
            notification_policy (capo_devops_agent.types.notification_policy.NotificationPolicy, optional): <p>The notification policy to set on the association. It replaces the stored policy: a policy without <code>delivery</code> turns notifications on, and one without <code>filter</code> removes the filter. If you omit this field, the stored policy doesn't change.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_association_input.UpdateAssociationInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_association_output.UpdateAssociationOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_association

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_association.async_update_association(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.update_association_input.UpdateAssociationInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.update_association_input

            return capo_devops_agent.types.update_association_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_devops_agent.types.update_association_output.UpdateAssociationOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.update_association_output

            return capo_devops_agent.types.update_association_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAssociation",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_devops_agent.types.update_association_input.UpdateAssociationInput = {
            "agent_space_id": agent_space_id,
            "association_id": association_id,
            "configuration": configuration,
        }
        if capabilities is not None:
            input_["capabilities"] = capabilities
        if notification_policy is not None:
            input_["notification_policy"] = notification_policy

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_service(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        association_id: "capo_devops_agent.types.association_id.AssociationId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> (
        "capo_devops_agent.types.disassociate_service_output.DisassociateServiceOutput"
    ):
        """<p>Deletes a specific service association from an AgentSpace. This operation is idempotent and returns a 204 No Content response on success.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            association_id (str): <p>The unique identifier of the given association.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.disassociate_service_input.DisassociateServiceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.disassociate_service_output.DisassociateServiceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.disassociate_service

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.disassociate_service.async_disassociate_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateService")
        )
        input_: capo_devops_agent.types.disassociate_service_input.DisassociateServiceInput = {
            "agent_space_id": agent_space_id,
            "association_id": association_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_webhooks(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        association_id: "capo_devops_agent.types.association_id.AssociationId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.list_webhooks_output.ListWebhooksOutput":
        """<p>List all webhooks for given Association</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            association_id (str): <p>The unique identifier of the given association.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_webhooks_input.ListWebhooksInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_webhooks_output.ListWebhooksOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_webhooks

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_webhooks.async_list_webhooks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListWebhooks")
        )
        input_: capo_devops_agent.types.list_webhooks_input.ListWebhooksInput = {
            "agent_space_id": agent_space_id,
            "association_id": association_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_associations(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        filter_service_types: Optional[str] = None,
    ) -> "capo_devops_agent.types.list_associations_output.ListAssociationsOutput":
        """<p>List all associations for given AgentSpace</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>
            max_results (int, optional): <p>Maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>Token for the next page of results.</p>
            filter_service_types (str, optional): <p>A comma-separated list of service types to filter list associations output</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_associations_input.ListAssociationsInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_associations_output.ListAssociationsOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_associations

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_associations.async_list_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.list_associations_output.ListAssociationsOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.list_associations_output

            return capo_devops_agent.types.list_associations_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAssociations", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.list_associations_input.ListAssociationsInput = {
            "agent_space_id": agent_space_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filter_service_types is not None:
            input_["filter_service_types"] = filter_service_types

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_associations(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        filter_service_types: Optional[str] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.association.Association]":
        _token = next_token
        while True:
            _response = await self.list_associations(
                config_overrides=config_overrides,
                agent_space_id=agent_space_id,
                max_results=max_results,
                next_token=_token,
                filter_service_types=filter_service_types,
            )
            _page = _resolve_path(_response, ("associations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def validate_aws_associations(
        self,
        *,
        agent_space_id: "capo_devops_agent.types.agent_space_id.AgentSpaceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.validate_aws_associations_output.ValidateAwsAssociationsOutput":
        """<p>Validates an aws association and set status and returns a 204 No Content response on success.</p>

        Args:
            agent_space_id (str): <p>The unique identifier of the AgentSpace</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.validate_aws_associations_input.ValidateAwsAssociationsInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.validate_aws_associations_output.ValidateAwsAssociationsOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.validate_aws_associations

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.validate_aws_associations.async_validate_aws_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ValidateAwsAssociations")
        )
        input_: capo_devops_agent.types.validate_aws_associations_input.ValidateAwsAssociationsInput = {
            "agent_space_id": agent_space_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_private_connection(
        self,
        *,
        name: "capo_devops_agent.types.private_connection_name.PrivateConnectionName",
        mode: "capo_devops_agent.types.private_connection_mode.PrivateConnectionMode",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        tags: Optional["capo_devops_agent.types.tags.Tags"] = None,
    ) -> "capo_devops_agent.types.create_private_connection_output.CreatePrivateConnectionOutput":
        """<p>Creates a Private Connection to a target resource.</p>

        Args:
            name (str): <p>Unique name for this Private Connection within the account.</p>
            mode (capo_devops_agent.types.private_connection_mode.PrivateConnectionMode): <p>Private Connection mode configuration.</p>
            tags (dict[str, str], optional): <p>Tags to add to the Private Connection at creation time.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.create_private_connection_input.CreatePrivateConnectionInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.create_private_connection_output.CreatePrivateConnectionOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.create_private_connection

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.create_private_connection.async_create_private_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePrivateConnection")
        )
        input_: capo_devops_agent.types.create_private_connection_input.CreatePrivateConnectionInput = {
            "name": name,
            "mode": mode,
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

    async def describe_private_connection(
        self,
        *,
        name: "capo_devops_agent.types.private_connection_name.PrivateConnectionName",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.describe_private_connection_output.DescribePrivateConnectionOutput":
        """<p>Retrieves details of an existing Private Connection.</p>

        Args:
            name (str): <p>The name of the Private Connection.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.describe_private_connection_input.DescribePrivateConnectionInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.describe_private_connection_output.DescribePrivateConnectionOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.describe_private_connection

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.describe_private_connection.async_describe_private_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DescribePrivateConnection")
        )
        input_: capo_devops_agent.types.describe_private_connection_input.DescribePrivateConnectionInput = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_private_connection(
        self,
        *,
        name: "capo_devops_agent.types.private_connection_name.PrivateConnectionName",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.delete_private_connection_output.DeletePrivateConnectionOutput":
        """<p>Deletes a Private Connection. The deletion is asynchronous and returns DELETE_IN_PROGRESS status.</p>

        Args:
            name (str): <p>The name of the Private Connection.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.delete_private_connection_input.DeletePrivateConnectionInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.delete_private_connection_output.DeletePrivateConnectionOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.delete_private_connection

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.delete_private_connection.async_delete_private_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePrivateConnection")
        )
        input_: capo_devops_agent.types.delete_private_connection_input.DeletePrivateConnectionInput = {
            "name": name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_private_connections(
        self, *, config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None
    ) -> "capo_devops_agent.types.list_private_connections_output.ListPrivateConnectionsOutput":
        """<p>Lists all Private Connections in the caller's account.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_private_connections_input.ListPrivateConnectionsInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_private_connections_output.ListPrivateConnectionsOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_private_connections

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_private_connections.async_list_private_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPrivateConnections")
        )
        input_: capo_devops_agent.types.list_private_connections_input.ListPrivateConnectionsInput = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_private_connection_certificate(
        self,
        *,
        name: "capo_devops_agent.types.private_connection_name.PrivateConnectionName",
        certificate: "capo_devops_agent.types.certificate_string.CertificateString",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.update_private_connection_certificate_output.UpdatePrivateConnectionCertificateOutput":
        """<p>Updates the certificate associated with a Private Connection.</p>

        Args:
            name (str): <p>The name of the Private Connection.</p>
            certificate (str): <p>The new certificate for the Private Connection.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.update_private_connection_certificate_input.UpdatePrivateConnectionCertificateInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.update_private_connection_certificate_output.UpdatePrivateConnectionCertificateOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.update_private_connection_certificate

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.update_private_connection_certificate.async_update_private_connection_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePrivateConnectionCertificate")
        )
        input_: capo_devops_agent.types.update_private_connection_certificate_input.UpdatePrivateConnectionCertificateInput = {
            "name": name,
            "certificate": certificate,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_service(
        self,
        *,
        service: "capo_devops_agent.types.post_register_service_supported_service.PostRegisterServiceSupportedService",
        service_details: "capo_devops_agent.types.service_details.ServiceDetails",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        kms_key_arn: Optional["capo_devops_agent.types.kms_key_arn.KmsKeyArn"] = None,
        private_connection_name: Optional[
            "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
        ] = None,
        target_url_private_connection_name: Optional[
            "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
        ] = None,
        exchange_url_private_connection_name: Optional[
            "capo_devops_agent.types.private_connection_name.PrivateConnectionName"
        ] = None,
        name: Optional[
            "capo_devops_agent.types.service_name_input.ServiceNameInput"
        ] = None,
        tags: Optional["capo_devops_agent.types.tags.Tags"] = None,
    ) -> "capo_devops_agent.types.register_service_output.RegisterServiceOutput":
        """<p>This operation registers the specified service</p>

        Args:
            service_details (capo_devops_agent.types.service_details.ServiceDetails): <p>Service-specific authorization configuration parameters</p>
            kms_key_arn (str, optional): <p>The ARN of the AWS Key Management Service (AWS KMS) customer managed key that's used to encrypt resources.</p>
            private_connection_name (str, optional): <p>The name of the private connection to use for VPC connectivity.</p>
            target_url_private_connection_name (str, optional): <p>The name of the private connection to use for API calls (target URL) only. Cannot be specified when privateConnectionName is provided.</p>
            exchange_url_private_connection_name (str, optional): <p>The name of the private connection to use for OAuth token exchange requests only. Cannot be specified when privateConnectionName is provided.</p>
            name (str, optional): <p>The display name for the service registration.</p>
            tags (dict[str, str], optional): <p>Tags to add to the Service at registration time.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.register_service_input.RegisterServiceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.register_service_output.RegisterServiceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.register_service

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.register_service.async_register_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_devops_agent.types.register_service_input.RegisterServiceInput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.register_service_input

            return capo_devops_agent.types.register_service_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("RegisterService", redact_input=_redact_input),
        )
        input_: capo_devops_agent.types.register_service_input.RegisterServiceInput = {
            "service": service,
            "service_details": service_details,
        }
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if private_connection_name is not None:
            input_["private_connection_name"] = private_connection_name
        if target_url_private_connection_name is not None:
            input_["target_url_private_connection_name"] = (
                target_url_private_connection_name
            )
        if exchange_url_private_connection_name is not None:
            input_["exchange_url_private_connection_name"] = (
                exchange_url_private_connection_name
            )
        if name is not None:
            input_["name"] = name
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_service(
        self,
        *,
        service_id: "capo_devops_agent.types.service_id.ServiceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.get_service_output.GetServiceOutput":
        """<p>Retrieves given service by it's unique identifier</p>

        Args:
            service_id (str): <p>The unique identifier of the given service.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.get_service_input.GetServiceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.get_service_output.GetServiceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.get_service

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.get_service.async_get_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.get_service_output.GetServiceOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.get_service_output

            return capo_devops_agent.types.get_service_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetService", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.get_service_input.GetServiceInput = {
            "service_id": service_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_service(
        self,
        *,
        service_id: "capo_devops_agent.types.service_id.ServiceId",
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
    ) -> "capo_devops_agent.types.deregister_service_output.DeregisterServiceOutput":
        """<p>Deregister a service</p>

        Args:
            service_id (str): <p>The service id to deregister. A service can only be deregistered if it is not associated with any AgentSpace.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.deregister_service_input.DeregisterServiceInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.deregister_service_output.DeregisterServiceOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.deregister_service

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.deregister_service.async_deregister_service(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterService")
        )
        input_: capo_devops_agent.types.deregister_service_input.DeregisterServiceInput = {
            "service_id": service_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_services(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        filter_service_type: Optional["capo_devops_agent.types.service.Service"] = None,
    ) -> "capo_devops_agent.types.list_services_output.ListServicesOutput":
        """<p>List a list of registered service on the account level.</p>

        Args:
            max_results (int, optional): <p>Maximum number of results to return in a single call.</p>
            next_token (str, optional): <p>Token for the next page of results.</p>
            filter_service_type (capo_devops_agent.types.service.Service, optional): <p>Optional filter to list only services of a specific type.</p>

        Raises:
            capo_devops_agent.errors.access_denied_exception.AccessDeniedException: <p>Access to the requested resource is denied due to insufficient permissions.</p>
            capo_devops_agent.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource.</p>
            capo_devops_agent.errors.content_size_exceeded_exception.ContentSizeExceededException: <p>This exception is thrown when the content size exceeds the allowed limit.</p>
            capo_devops_agent.errors.internal_server_exception.InternalServerException: <p>This exception is thrown when an unexpected error occurs in the processing of a request.</p>
            capo_devops_agent.errors.invalid_parameter_exception.InvalidParameterException: <p>One or more parameters provided in the request are invalid.</p>
            capo_devops_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource could not be found.</p>
            capo_devops_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed the service quota limit.</p>
            capo_devops_agent.errors.throttling_exception.ThrottlingException: <p>The request was throttled due to too many requests. Please slow down and try again.</p>
            capo_devops_agent.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by the service.</p>
            capo_devops_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_devops_agent.types.list_services_input.ListServicesInput]",
        ) -> AsyncOperationResponse[
            "capo_devops_agent.types.list_services_output.ListServicesOutput"
        ]:
            import capo_devops_agent._operations.dev_ops_agent.list_services

            (
                output,
                http_response,
            ) = await capo_devops_agent._operations.dev_ops_agent.list_services.async_list_services(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_devops_agent.types.list_services_output.ListServicesOutput",
        ) -> dict[str, Any]:
            import capo_devops_agent.types.list_services_output

            return capo_devops_agent.types.list_services_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListServices", redact_output=_redact_output),
        )
        input_: capo_devops_agent.types.list_services_input.ListServicesInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filter_service_type is not None:
            input_["filter_service_type"] = filter_service_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_services(
        self,
        *,
        config_overrides: Optional[AsyncDevOpsAgentClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_devops_agent.types.next_token.NextToken"] = None,
        filter_service_type: Optional["capo_devops_agent.types.service.Service"] = None,
    ) -> "AsyncIterator[capo_devops_agent.types.registered_service.RegisteredService]":
        _token = next_token
        while True:
            _response = await self.list_services(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                filter_service_type=filter_service_type,
            )
            _page = _resolve_path(_response, ("services",))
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
