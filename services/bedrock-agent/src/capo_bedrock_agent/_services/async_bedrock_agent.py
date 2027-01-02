"""Generated from Smithy shape ``com.amazonaws.bedrockagent#AmazonBedrockAgentBuildTimeLambda``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_bedrock_agent._auth._signers
import capo_bedrock_agent._auth._sigv4
from capo_bedrock_agent._auth._identity import Credentials
from capo_bedrock_agent._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_bedrock_agent._auth._zapros_handler import AuthMiddleware
from capo_bedrock_agent._pagination import resolve_path as _resolve_path
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.action_group_resource import (
    AsyncActionGroupResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.agent_collaborator_resource import (
    AsyncAgentCollaboratorResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.agent_resource import (
    AsyncAgentResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.alias_resource import (
    AsyncAliasResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.data_source_resource import (
    AsyncDataSourceResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.flow_resource import (
    AsyncFlowResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.ingestion_job_resource import (
    AsyncIngestionJobResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.knowledge_base_document_resource import (
    AsyncKnowledgeBaseDocumentResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.knowledge_base_resource import (
    AsyncKnowledgeBaseResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.prompt_resource import (
    AsyncPromptResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.retrieval_instruction_resource import (
    AsyncRetrievalInstructionResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.tagging_resource import (
    AsyncTaggingResource,
)
from capo_bedrock_agent._resources.amazon_bedrock_agent_build_time_lambda.version_resource import (
    AsyncVersionResource,
)
from capo_bedrock_agent._services._aws_config import aaws_config
from capo_bedrock_agent._services._pipeline import (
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
    import capo_bedrock_agent.types.action_group_executor
    import capo_bedrock_agent.types.action_group_signature
    import capo_bedrock_agent.types.action_group_signature_params
    import capo_bedrock_agent.types.action_group_state
    import capo_bedrock_agent.types.action_group_summary
    import capo_bedrock_agent.types.agent_alias_id
    import capo_bedrock_agent.types.agent_alias_routing_configuration
    import capo_bedrock_agent.types.agent_alias_summary
    import capo_bedrock_agent.types.agent_collaboration
    import capo_bedrock_agent.types.agent_collaborator_summary
    import capo_bedrock_agent.types.agent_descriptor
    import capo_bedrock_agent.types.agent_knowledge_base_summary
    import capo_bedrock_agent.types.agent_role_arn
    import capo_bedrock_agent.types.agent_summary
    import capo_bedrock_agent.types.agent_version_summary
    import capo_bedrock_agent.types.alias_invocation_state
    import capo_bedrock_agent.types.api_schema
    import capo_bedrock_agent.types.associate_agent_collaborator_request
    import capo_bedrock_agent.types.associate_agent_collaborator_response
    import capo_bedrock_agent.types.associate_agent_knowledge_base_request
    import capo_bedrock_agent.types.associate_agent_knowledge_base_response
    import capo_bedrock_agent.types.client_token
    import capo_bedrock_agent.types.collaboration_instruction
    import capo_bedrock_agent.types.create_agent_action_group_request
    import capo_bedrock_agent.types.create_agent_action_group_response
    import capo_bedrock_agent.types.create_agent_alias_request
    import capo_bedrock_agent.types.create_agent_alias_response
    import capo_bedrock_agent.types.create_agent_request
    import capo_bedrock_agent.types.create_agent_response
    import capo_bedrock_agent.types.create_data_source_request
    import capo_bedrock_agent.types.create_data_source_response
    import capo_bedrock_agent.types.create_flow_alias_request
    import capo_bedrock_agent.types.create_flow_alias_response
    import capo_bedrock_agent.types.create_flow_request
    import capo_bedrock_agent.types.create_flow_response
    import capo_bedrock_agent.types.create_flow_version_request
    import capo_bedrock_agent.types.create_flow_version_response
    import capo_bedrock_agent.types.create_knowledge_base_request
    import capo_bedrock_agent.types.create_knowledge_base_response
    import capo_bedrock_agent.types.create_prompt_request
    import capo_bedrock_agent.types.create_prompt_response
    import capo_bedrock_agent.types.create_prompt_version_request
    import capo_bedrock_agent.types.create_prompt_version_response
    import capo_bedrock_agent.types.create_retrieval_instruction_request
    import capo_bedrock_agent.types.create_retrieval_instruction_response
    import capo_bedrock_agent.types.create_retrieval_instruction_version_request
    import capo_bedrock_agent.types.create_retrieval_instruction_version_response
    import capo_bedrock_agent.types.create_vpc_configuration_request
    import capo_bedrock_agent.types.create_vpc_configuration_response
    import capo_bedrock_agent.types.custom_orchestration
    import capo_bedrock_agent.types.data_deletion_policy
    import capo_bedrock_agent.types.data_source_configuration
    import capo_bedrock_agent.types.data_source_summary
    import capo_bedrock_agent.types.delete_agent_action_group_request
    import capo_bedrock_agent.types.delete_agent_action_group_response
    import capo_bedrock_agent.types.delete_agent_alias_request
    import capo_bedrock_agent.types.delete_agent_alias_response
    import capo_bedrock_agent.types.delete_agent_request
    import capo_bedrock_agent.types.delete_agent_response
    import capo_bedrock_agent.types.delete_agent_version_request
    import capo_bedrock_agent.types.delete_agent_version_response
    import capo_bedrock_agent.types.delete_data_source_request
    import capo_bedrock_agent.types.delete_data_source_response
    import capo_bedrock_agent.types.delete_flow_alias_request
    import capo_bedrock_agent.types.delete_flow_alias_response
    import capo_bedrock_agent.types.delete_flow_request
    import capo_bedrock_agent.types.delete_flow_response
    import capo_bedrock_agent.types.delete_flow_version_request
    import capo_bedrock_agent.types.delete_flow_version_response
    import capo_bedrock_agent.types.delete_knowledge_base_documents_request
    import capo_bedrock_agent.types.delete_knowledge_base_documents_response
    import capo_bedrock_agent.types.delete_knowledge_base_request
    import capo_bedrock_agent.types.delete_knowledge_base_response
    import capo_bedrock_agent.types.delete_prompt_request
    import capo_bedrock_agent.types.delete_prompt_response
    import capo_bedrock_agent.types.delete_resource_policy_request
    import capo_bedrock_agent.types.delete_resource_policy_response
    import capo_bedrock_agent.types.delete_retrieval_instruction_request
    import capo_bedrock_agent.types.delete_retrieval_instruction_response
    import capo_bedrock_agent.types.delete_vpc_configuration_request
    import capo_bedrock_agent.types.delete_vpc_configuration_response
    import capo_bedrock_agent.types.description
    import capo_bedrock_agent.types.disassociate_agent_collaborator_request
    import capo_bedrock_agent.types.disassociate_agent_collaborator_response
    import capo_bedrock_agent.types.disassociate_agent_knowledge_base_request
    import capo_bedrock_agent.types.disassociate_agent_knowledge_base_response
    import capo_bedrock_agent.types.document_identifiers
    import capo_bedrock_agent.types.draft_version
    import capo_bedrock_agent.types.flow_alias_concurrency_configuration
    import capo_bedrock_agent.types.flow_alias_identifier
    import capo_bedrock_agent.types.flow_alias_routing_configuration
    import capo_bedrock_agent.types.flow_alias_summary
    import capo_bedrock_agent.types.flow_definition
    import capo_bedrock_agent.types.flow_description
    import capo_bedrock_agent.types.flow_execution_role_arn
    import capo_bedrock_agent.types.flow_identifier
    import capo_bedrock_agent.types.flow_name
    import capo_bedrock_agent.types.flow_summary
    import capo_bedrock_agent.types.flow_version_summary
    import capo_bedrock_agent.types.function_schema
    import capo_bedrock_agent.types.get_agent_action_group_request
    import capo_bedrock_agent.types.get_agent_action_group_response
    import capo_bedrock_agent.types.get_agent_alias_request
    import capo_bedrock_agent.types.get_agent_alias_response
    import capo_bedrock_agent.types.get_agent_collaborator_request
    import capo_bedrock_agent.types.get_agent_collaborator_response
    import capo_bedrock_agent.types.get_agent_knowledge_base_request
    import capo_bedrock_agent.types.get_agent_knowledge_base_response
    import capo_bedrock_agent.types.get_agent_request
    import capo_bedrock_agent.types.get_agent_response
    import capo_bedrock_agent.types.get_agent_version_request
    import capo_bedrock_agent.types.get_agent_version_response
    import capo_bedrock_agent.types.get_data_source_request
    import capo_bedrock_agent.types.get_data_source_response
    import capo_bedrock_agent.types.get_flow_alias_request
    import capo_bedrock_agent.types.get_flow_alias_response
    import capo_bedrock_agent.types.get_flow_request
    import capo_bedrock_agent.types.get_flow_response
    import capo_bedrock_agent.types.get_flow_version_request
    import capo_bedrock_agent.types.get_flow_version_response
    import capo_bedrock_agent.types.get_ingestion_job_request
    import capo_bedrock_agent.types.get_ingestion_job_response
    import capo_bedrock_agent.types.get_knowledge_base_documents_request
    import capo_bedrock_agent.types.get_knowledge_base_documents_response
    import capo_bedrock_agent.types.get_knowledge_base_request
    import capo_bedrock_agent.types.get_knowledge_base_response
    import capo_bedrock_agent.types.get_prompt_request
    import capo_bedrock_agent.types.get_prompt_response
    import capo_bedrock_agent.types.get_resource_policy_request
    import capo_bedrock_agent.types.get_resource_policy_response
    import capo_bedrock_agent.types.get_retrieval_instruction_request
    import capo_bedrock_agent.types.get_retrieval_instruction_response
    import capo_bedrock_agent.types.get_vpc_configuration_request
    import capo_bedrock_agent.types.get_vpc_configuration_response
    import capo_bedrock_agent.types.guardrail_configuration
    import capo_bedrock_agent.types.host_header
    import capo_bedrock_agent.types.id
    import capo_bedrock_agent.types.included_data
    import capo_bedrock_agent.types.ingest_knowledge_base_documents_request
    import capo_bedrock_agent.types.ingest_knowledge_base_documents_response
    import capo_bedrock_agent.types.ingestion_job_filters
    import capo_bedrock_agent.types.ingestion_job_sort_by
    import capo_bedrock_agent.types.ingestion_job_summary
    import capo_bedrock_agent.types.instruction
    import capo_bedrock_agent.types.kms_key_arn
    import capo_bedrock_agent.types.knowledge_base_configuration
    import capo_bedrock_agent.types.knowledge_base_document_detail
    import capo_bedrock_agent.types.knowledge_base_documents
    import capo_bedrock_agent.types.knowledge_base_role_arn
    import capo_bedrock_agent.types.knowledge_base_state
    import capo_bedrock_agent.types.knowledge_base_summary
    import capo_bedrock_agent.types.list_agent_action_groups_request
    import capo_bedrock_agent.types.list_agent_action_groups_response
    import capo_bedrock_agent.types.list_agent_aliases_request
    import capo_bedrock_agent.types.list_agent_aliases_response
    import capo_bedrock_agent.types.list_agent_collaborators_request
    import capo_bedrock_agent.types.list_agent_collaborators_response
    import capo_bedrock_agent.types.list_agent_knowledge_bases_request
    import capo_bedrock_agent.types.list_agent_knowledge_bases_response
    import capo_bedrock_agent.types.list_agent_versions_request
    import capo_bedrock_agent.types.list_agent_versions_response
    import capo_bedrock_agent.types.list_agents_request
    import capo_bedrock_agent.types.list_agents_response
    import capo_bedrock_agent.types.list_data_sources_request
    import capo_bedrock_agent.types.list_data_sources_response
    import capo_bedrock_agent.types.list_flow_aliases_request
    import capo_bedrock_agent.types.list_flow_aliases_response
    import capo_bedrock_agent.types.list_flow_versions_request
    import capo_bedrock_agent.types.list_flow_versions_response
    import capo_bedrock_agent.types.list_flows_request
    import capo_bedrock_agent.types.list_flows_response
    import capo_bedrock_agent.types.list_ingestion_jobs_request
    import capo_bedrock_agent.types.list_ingestion_jobs_response
    import capo_bedrock_agent.types.list_knowledge_base_documents_request
    import capo_bedrock_agent.types.list_knowledge_base_documents_response
    import capo_bedrock_agent.types.list_knowledge_bases_request
    import capo_bedrock_agent.types.list_knowledge_bases_response
    import capo_bedrock_agent.types.list_prompts_request
    import capo_bedrock_agent.types.list_prompts_response
    import capo_bedrock_agent.types.list_retrieval_instruction_versions_request
    import capo_bedrock_agent.types.list_retrieval_instruction_versions_response
    import capo_bedrock_agent.types.list_retrieval_instructions_request
    import capo_bedrock_agent.types.list_retrieval_instructions_response
    import capo_bedrock_agent.types.list_tags_for_resource_request
    import capo_bedrock_agent.types.list_tags_for_resource_response
    import capo_bedrock_agent.types.list_vpc_configurations_request
    import capo_bedrock_agent.types.list_vpc_configurations_response
    import capo_bedrock_agent.types.max_results
    import capo_bedrock_agent.types.memory_configuration
    import capo_bedrock_agent.types.metadata_configurations
    import capo_bedrock_agent.types.model_identifier
    import capo_bedrock_agent.types.name
    import capo_bedrock_agent.types.next_token
    import capo_bedrock_agent.types.numerical_version
    import capo_bedrock_agent.types.orchestration_type
    import capo_bedrock_agent.types.port
    import capo_bedrock_agent.types.prepare_agent_request
    import capo_bedrock_agent.types.prepare_agent_response
    import capo_bedrock_agent.types.prepare_flow_request
    import capo_bedrock_agent.types.prepare_flow_response
    import capo_bedrock_agent.types.prompt_description
    import capo_bedrock_agent.types.prompt_identifier
    import capo_bedrock_agent.types.prompt_name
    import capo_bedrock_agent.types.prompt_override_configuration
    import capo_bedrock_agent.types.prompt_summary
    import capo_bedrock_agent.types.prompt_variant_list
    import capo_bedrock_agent.types.prompt_variant_name
    import capo_bedrock_agent.types.put_resource_policy_request
    import capo_bedrock_agent.types.put_resource_policy_response
    import capo_bedrock_agent.types.relay_conversation_history
    import capo_bedrock_agent.types.resource_arn
    import capo_bedrock_agent.types.resource_policy
    import capo_bedrock_agent.types.resource_target
    import capo_bedrock_agent.types.retrieval_instruction_content
    import capo_bedrock_agent.types.retrieval_instruction_description
    import capo_bedrock_agent.types.retrieval_instruction_id
    import capo_bedrock_agent.types.retrieval_instruction_max_results
    import capo_bedrock_agent.types.retrieval_instruction_name
    import capo_bedrock_agent.types.retrieval_instruction_numerical_version
    import capo_bedrock_agent.types.retrieval_instruction_status
    import capo_bedrock_agent.types.retrieval_instruction_summary
    import capo_bedrock_agent.types.retrieval_instruction_version_selector
    import capo_bedrock_agent.types.retrieval_instruction_version_summary
    import capo_bedrock_agent.types.revision_id
    import capo_bedrock_agent.types.server_side_encryption_configuration
    import capo_bedrock_agent.types.session_ttl
    import capo_bedrock_agent.types.start_ingestion_job_request
    import capo_bedrock_agent.types.start_ingestion_job_response
    import capo_bedrock_agent.types.stop_ingestion_job_request
    import capo_bedrock_agent.types.stop_ingestion_job_response
    import capo_bedrock_agent.types.storage_configuration
    import capo_bedrock_agent.types.subnet_id_list
    import capo_bedrock_agent.types.tag_key_list
    import capo_bedrock_agent.types.tag_resource_request
    import capo_bedrock_agent.types.tag_resource_response
    import capo_bedrock_agent.types.taggable_resources_arn
    import capo_bedrock_agent.types.tags_map
    import capo_bedrock_agent.types.tls_server_name
    import capo_bedrock_agent.types.trusted_identity_sources
    import capo_bedrock_agent.types.untag_resource_request
    import capo_bedrock_agent.types.untag_resource_response
    import capo_bedrock_agent.types.update_agent_action_group_request
    import capo_bedrock_agent.types.update_agent_action_group_response
    import capo_bedrock_agent.types.update_agent_alias_request
    import capo_bedrock_agent.types.update_agent_alias_response
    import capo_bedrock_agent.types.update_agent_collaborator_request
    import capo_bedrock_agent.types.update_agent_collaborator_response
    import capo_bedrock_agent.types.update_agent_knowledge_base_request
    import capo_bedrock_agent.types.update_agent_knowledge_base_response
    import capo_bedrock_agent.types.update_agent_request
    import capo_bedrock_agent.types.update_agent_response
    import capo_bedrock_agent.types.update_data_source_request
    import capo_bedrock_agent.types.update_data_source_response
    import capo_bedrock_agent.types.update_flow_alias_request
    import capo_bedrock_agent.types.update_flow_alias_response
    import capo_bedrock_agent.types.update_flow_request
    import capo_bedrock_agent.types.update_flow_response
    import capo_bedrock_agent.types.update_knowledge_base_request
    import capo_bedrock_agent.types.update_knowledge_base_response
    import capo_bedrock_agent.types.update_prompt_request
    import capo_bedrock_agent.types.update_prompt_response
    import capo_bedrock_agent.types.update_retrieval_instruction_request
    import capo_bedrock_agent.types.update_retrieval_instruction_response
    import capo_bedrock_agent.types.user_context_mode_for_retrieval
    import capo_bedrock_agent.types.validate_flow_definition_request
    import capo_bedrock_agent.types.validate_flow_definition_response
    import capo_bedrock_agent.types.vector_ingestion_configuration
    import capo_bedrock_agent.types.version
    import capo_bedrock_agent.types.vpc_configuration_description
    import capo_bedrock_agent.types.vpc_configuration_id
    import capo_bedrock_agent.types.vpc_configuration_name
    import capo_bedrock_agent.types.vpc_configuration_status
    import capo_bedrock_agent.types.vpc_configuration_summary
    import capo_bedrock_agent.types.vpc_id
    import capo_bedrock_agent.types.vpc_protocol
    import capo_bedrock_agent.types.vpc_resolution_mode


class AsyncBedrockAgentClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncBedrockAgentClient:
    """A client for the ``BedrockAgent`` service.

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
        self._config = AsyncBedrockAgentClientConfig(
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

        # resources
        self.action_group_resource = AsyncActionGroupResource(self)
        self.agent_collaborator_resource = AsyncAgentCollaboratorResource(self)
        self.agent_resource = AsyncAgentResource(self)
        self.alias_resource = AsyncAliasResource(self)
        self.data_source_resource = AsyncDataSourceResource(self)
        self.flow_resource = AsyncFlowResource(self)
        self.ingestion_job_resource = AsyncIngestionJobResource(self)
        self.knowledge_base_document_resource = AsyncKnowledgeBaseDocumentResource(self)
        self.knowledge_base_resource = AsyncKnowledgeBaseResource(self)
        self.prompt_resource = AsyncPromptResource(self)
        self.retrieval_instruction_resource = AsyncRetrievalInstructionResource(self)
        self.tagging_resource = AsyncTaggingResource(self)
        self.version_resource = AsyncVersionResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncBedrockAgentClientConfig = config_overrides or {}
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

    async def create_vpc_configuration(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        vpc_id: "capo_bedrock_agent.types.vpc_id.VpcId",
        subnet_ids: "capo_bedrock_agent.types.subnet_id_list.SubnetIdList",
        resource_target: "capo_bedrock_agent.types.resource_target.ResourceTarget",
        port: "capo_bedrock_agent.types.port.Port",
        protocol: "capo_bedrock_agent.types.vpc_protocol.VpcProtocol",
        resolution_mode: "capo_bedrock_agent.types.vpc_resolution_mode.VpcResolutionMode",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        host_header: Optional["capo_bedrock_agent.types.host_header.HostHeader"] = None,
        tls_server_name: Optional[
            "capo_bedrock_agent.types.tls_server_name.TlsServerName"
        ] = None,
        name: Optional[
            "capo_bedrock_agent.types.vpc_configuration_name.VpcConfigurationName"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.vpc_configuration_description.VpcConfigurationDescription"
        ] = None,
    ) -> "capo_bedrock_agent.types.create_vpc_configuration_response.CreateVpcConfigurationResponse":
        """<p>Creates a VPC configuration that lets a knowledge base connect to a resource in your private VPC. This operation is asynchronous: it returns a <code>vpcConfigurationId</code> with status <code>CREATING</code>. Poll <code>GetVpcConfiguration</code> until the status becomes <code>CREATED</code> or <code>CREATE_FAILED</code>.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to associate this VPC configuration with.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error.</p>
            vpc_id (str): <p>The identifier of the VPC that the knowledge base connects through to reach the resource.</p>
            subnet_ids (list[str]): <p>The subnets, in the VPC identified by <code>vpcId</code>, that the knowledge base uses to connect to the resource.</p>
            resource_target (str): <p>The private IPv4 address or DNS name of the resource you want the knowledge base to reach. The target must be privately reachable from inside your VPC, such as an internal load balancer or a private IP. The following are not supported:</p> <ul> <li> <p>Internet-facing endpoints</p> </li> <li> <p>Loopback addresses</p> </li> <li> <p>Link-local addresses</p> </li> <li> <p>Wildcard addresses</p> </li> <li> <p>Multicast addresses</p> </li> <li> <p>IPv6 literals</p> </li> </ul>
            port (int): <p>The port on which to reach the resource.</p>
            protocol (capo_bedrock_agent.types.vpc_protocol.VpcProtocol): <p>The protocol used to connect to the resource. Specify <code>HTTP</code> for plaintext or <code>HTTPS</code> for TLS. When you specify <code>HTTPS</code>, you must also provide <code>tlsServerName</code>.</p>
            resolution_mode (capo_bedrock_agent.types.vpc_resolution_mode.VpcResolutionMode): <p>Controls how a domain-name <code>resourceTarget</code> is resolved. This applies only when the target is a domain name; it has no effect for IP-address targets, which have no name to resolve. In all cases the resolved address must be reachable from inside your VPC. Valid values:</p> <ul> <li> <p> <code>IN_VPC</code> (default, recommended) – The target domain name is resolved privately, using the DNS resolvers of the VPC, such as private Route 53 hosted zones or on-premises DNS reachable from the VPC. Use this for targets that are private to your VPC, such as internal load balancers, private hosted-zone names, or on-premises hosts.</p> </li> <li> <p> <code>PUBLIC</code> – The target domain name is resolved against public DNS resolvers. Select this only when the target's domain name must be resolved through public DNS and the resulting address is still reachable from the VPC, an uncommon split-horizon configuration. If you are unsure, use <code>IN_VPC</code>.</p> </li> </ul>
            host_header (str, optional): <p>An optional HTTP <code>Host</code> header value to send when invoking the resource. Set this only if your resource (or an upstream router or ingress) routes by the <code>Host</code> header and that host differs from the target. This setting is independent of <code>tlsServerName</code>.</p>
            tls_server_name (str, optional): <p>The expected TLS server name. The service matches this value against the Subject Alternative Names on your resource's TLS certificate during invocation. This field is required when <code>protocol</code> is <code>HTTPS</code>. Set it to a hostname on your certificate, such as <code>app.internal.example.com</code>. You can use a single leftmost wildcard, such as <code>*.example.com</code>. The value must be a hostname without a port.</p>
            name (str, optional): <p>An optional human-readable name for the VPC configuration. If you don't specify a name, the VPC configuration has no name.</p>
            description (str, optional): <p>An optional description of the VPC configuration. If you don't specify a description, the VPC configuration has no description.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_vpc_configuration_request.CreateVpcConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_vpc_configuration_response.CreateVpcConfigurationResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_vpc_configuration

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_vpc_configuration.async_create_vpc_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateVpcConfiguration")
        )
        input_: capo_bedrock_agent.types.create_vpc_configuration_request.CreateVpcConfigurationRequest = {
            "knowledge_base_id": knowledge_base_id,
            "vpc_id": vpc_id,
            "subnet_ids": subnet_ids,
            "resource_target": resource_target,
            "port": port,
            "protocol": protocol,
            "resolution_mode": resolution_mode,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if host_header is not None:
            input_["host_header"] = host_header
        if tls_server_name is not None:
            input_["tls_server_name"] = tls_server_name
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_policy(
        self,
        resource_arn: "capo_bedrock_agent.types.resource_arn.ResourceArn",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        expected_revision_id: Optional[
            "capo_bedrock_agent.types.revision_id.RevisionId"
        ] = None,
    ) -> "capo_bedrock_agent.types.delete_resource_policy_response.DeleteResourcePolicyResponse":
        """<p>Removes the resource policy associated with a knowledge base. After deletion, other AWS accounts can no longer access the knowledge base using cross-account permissions.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the knowledge base to remove the resource policy from.</p>
            expected_revision_id (str, optional): <p>The expected revision identifier of the resource policy. Use this to prevent conflicts when multiple users update the same policy concurrently.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_resource_policy_request.DeleteResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_resource_policy_response.DeleteResourcePolicyResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_resource_policy

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_resource_policy.async_delete_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePolicy")
        )
        input_: capo_bedrock_agent.types.delete_resource_policy_request.DeleteResourcePolicyRequest = {
            "resource_arn": resource_arn
        }
        if expected_revision_id is not None:
            input_["expected_revision_id"] = expected_revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_vpc_configuration(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        vpc_configuration_id: "capo_bedrock_agent.types.vpc_configuration_id.VpcConfigurationId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.delete_vpc_configuration_response.DeleteVpcConfigurationResponse":
        """<p>Deletes a VPC configuration. This operation is asynchronous: it returns status <code>DELETING</code>. Poll <code>GetVpcConfiguration</code> until it returns a <code>ResourceNotFoundException</code>, indicating the configuration is deleted. Delete requests are idempotent and safe to retry.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that owns the VPC configuration.</p>
            vpc_configuration_id (str): <p>The unique identifier of the VPC configuration to delete.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_vpc_configuration_request.DeleteVpcConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_vpc_configuration_response.DeleteVpcConfigurationResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_vpc_configuration

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_vpc_configuration.async_delete_vpc_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteVpcConfiguration")
        )
        input_: capo_bedrock_agent.types.delete_vpc_configuration_request.DeleteVpcConfigurationRequest = {
            "knowledge_base_id": knowledge_base_id,
            "vpc_configuration_id": vpc_configuration_id,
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
        resource_arn: "capo_bedrock_agent.types.resource_arn.ResourceArn",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Retrieves the resource policy associated with a knowledge base.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the knowledge base to retrieve the resource policy for.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_bedrock_agent.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_vpc_configuration(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        vpc_configuration_id: "capo_bedrock_agent.types.vpc_configuration_id.VpcConfigurationId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_vpc_configuration_response.GetVpcConfigurationResponse":
        """<p>Returns the details and current status of a single VPC configuration. Use this operation to poll for the outcome of an asynchronous create or delete.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that owns the VPC configuration.</p>
            vpc_configuration_id (str): <p>The unique identifier of the VPC configuration to retrieve.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_vpc_configuration_request.GetVpcConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_vpc_configuration_response.GetVpcConfigurationResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_vpc_configuration

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_vpc_configuration.async_get_vpc_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetVpcConfiguration")
        )
        input_: capo_bedrock_agent.types.get_vpc_configuration_request.GetVpcConfigurationRequest = {
            "knowledge_base_id": knowledge_base_id,
            "vpc_configuration_id": vpc_configuration_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_vpc_configurations(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        status_filter: Optional[
            "capo_bedrock_agent.types.vpc_configuration_status.VpcConfigurationStatus"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_vpc_configurations_response.ListVpcConfigurationsResponse":
        """<p>Returns a paginated list of the VPC configurations for a knowledge base. You can optionally filter by status. Use the <code>nextToken</code> parameter to retrieve additional results.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base whose VPC configurations you want to list.</p>
            status_filter (capo_bedrock_agent.types.vpc_configuration_status.VpcConfigurationStatus, optional): <p>The status to filter the results by. Only VPC configurations with the specified status are returned.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If more results are available, the response returns a <code>nextToken</code>.</p>
            next_token (str, optional): <p>A pagination token to retrieve the next page of results, returned in a previous response when more results are available.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_vpc_configurations_request.ListVpcConfigurationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_vpc_configurations_response.ListVpcConfigurationsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_vpc_configurations

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_vpc_configurations.async_list_vpc_configurations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListVpcConfigurations")
        )
        input_: capo_bedrock_agent.types.list_vpc_configurations_request.ListVpcConfigurationsRequest = {
            "knowledge_base_id": knowledge_base_id
        }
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

    async def iter_list_vpc_configurations(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        status_filter: Optional[
            "capo_bedrock_agent.types.vpc_configuration_status.VpcConfigurationStatus"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.vpc_configuration_summary.VpcConfigurationSummary]":
        _token = next_token
        while True:
            _response = await self.list_vpc_configurations(
                knowledge_base_id=knowledge_base_id,
                config_overrides=config_overrides,
                status_filter=status_filter,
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

    async def put_resource_policy(
        self,
        resource_arn: "capo_bedrock_agent.types.resource_arn.ResourceArn",
        *,
        policy: "capo_bedrock_agent.types.resource_policy.ResourcePolicy",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        expected_revision_id: Optional[
            "capo_bedrock_agent.types.revision_id.RevisionId"
        ] = None,
    ) -> "capo_bedrock_agent.types.put_resource_policy_response.PutResourcePolicyResponse":
        """<p>Associates a resource policy with a knowledge base. A resource policy allows other AWS accounts to access the knowledge base. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-cross-account.html">Cross-account access for knowledge bases</a>.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the knowledge base to attach the resource policy to.</p>
            policy (str): <p>The JSON-formatted resource policy to associate with the knowledge base.</p>
            expected_revision_id (str, optional): <p>The expected revision identifier of the resource policy. Use this to prevent conflicts when multiple users update the same policy concurrently. Specify the <code>revisionId</code> from the most recent <code>GetResourcePolicy</code> or <code>PutResourcePolicy</code> response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.put_resource_policy_request.PutResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.put_resource_policy_response.PutResourcePolicyResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePolicy")
        )
        input_: capo_bedrock_agent.types.put_resource_policy_request.PutResourcePolicyRequest = {
            "resource_arn": resource_arn,
            "policy": policy,
        }
        if expected_revision_id is not None:
            input_["expected_revision_id"] = expected_revision_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def validate_flow_definition(
        self,
        *,
        definition: "capo_bedrock_agent.types.flow_definition.FlowDefinition",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.validate_flow_definition_response.ValidateFlowDefinitionResponse":
        """<p>Validates the definition of a flow.</p>

        Args:
            definition (capo_bedrock_agent.types.flow_definition.FlowDefinition): <p>The definition of a flow to validate.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.validate_flow_definition_request.ValidateFlowDefinitionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.validate_flow_definition_response.ValidateFlowDefinitionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.validate_flow_definition

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.validate_flow_definition.async_validate_flow_definition(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.validate_flow_definition_request.ValidateFlowDefinitionRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.validate_flow_definition_request

            return capo_bedrock_agent.types.validate_flow_definition_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.validate_flow_definition_response.ValidateFlowDefinitionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.validate_flow_definition_response

            return capo_bedrock_agent.types.validate_flow_definition_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ValidateFlowDefinition",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.validate_flow_definition_request.ValidateFlowDefinitionRequest = {
            "definition": definition
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agent_action_group(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        action_group_name: "capo_bedrock_agent.types.name.Name",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        parent_action_group_signature: Optional[
            "capo_bedrock_agent.types.action_group_signature.ActionGroupSignature"
        ] = None,
        parent_action_group_signature_params: Optional[
            "capo_bedrock_agent.types.action_group_signature_params.ActionGroupSignatureParams"
        ] = None,
        action_group_executor: Optional[
            "capo_bedrock_agent.types.action_group_executor.ActionGroupExecutor"
        ] = None,
        api_schema: Optional["capo_bedrock_agent.types.api_schema.APISchema"] = None,
        action_group_state: Optional[
            "capo_bedrock_agent.types.action_group_state.ActionGroupState"
        ] = None,
        function_schema: Optional[
            "capo_bedrock_agent.types.function_schema.FunctionSchema"
        ] = None,
    ) -> "capo_bedrock_agent.types.create_agent_action_group_response.CreateAgentActionGroupResponse":
        """<p>Creates an action group for an agent. An action group represents the actions that an agent can carry out for the customer by defining the APIs that an agent can call and the logic for calling them.</p> <p>To allow your agent to request the user for additional information when trying to complete a task, add an action group with the <code>parentActionGroupSignature</code> field set to <code>AMAZON.UserInput</code>. </p> <p>To allow your agent to generate, run, and troubleshoot code when trying to complete a task, add an action group with the <code>parentActionGroupSignature</code> field set to <code>AMAZON.CodeInterpreter</code>. </p> <p>You must leave the <code>description</code>, <code>apiSchema</code>, and <code>actionGroupExecutor</code> fields blank for this action group. During orchestration, if your agent determines that it needs to invoke an API in an action group, but doesn't have enough information to complete the API request, it will invoke this action group instead and return an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Observation.html">Observation</a> reprompting the user for more information.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent for which to create the action group.</p>
            agent_version (str): <p>The version of the agent for which to create the action group.</p>
            action_group_name (str): <p>The name to give the action group.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            description (str, optional): <p>A description of the action group.</p>
            parent_action_group_signature (capo_bedrock_agent.types.action_group_signature.ActionGroupSignature, optional): <p>Specify a built-in or computer use action for this action group. If you specify a value, you must leave the <code>description</code>, <code>apiSchema</code>, and <code>actionGroupExecutor</code> fields empty for this action group. </p> <ul> <li> <p>To allow your agent to request the user for additional information when trying to complete a task, set this field to <code>AMAZON.UserInput</code>. </p> </li> <li> <p>To allow your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to <code>AMAZON.CodeInterpreter</code>.</p> </li> <li> <p>To allow your agent to use an Anthropic computer use tool, specify one of the following values. </p> <important> <p> Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. When operating computer use functionality, we recommend taking additional security precautions, such as executing computer actions in virtual environments with restricted data access and limited internet connectivity. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html">Configure an Amazon Bedrock Agent to complete tasks with computer use tools</a>. </p> </important> <ul> <li> <p> <code>ANTHROPIC.Computer</code> - Gives the agent permission to use the mouse and keyboard and take screenshots.</p> </li> <li> <p> <code>ANTHROPIC.TextEditor</code> - Gives the agent permission to view, create and edit files.</p> </li> <li> <p> <code>ANTHROPIC.Bash</code> - Gives the agent permission to run commands in a bash shell.</p> </li> </ul> </li> </ul>
            parent_action_group_signature_params (dict[str, str], optional): <p>The configuration settings for a computer use action.</p> <important> <p> Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html">Configure an Amazon Bedrock Agent to complete tasks with computer use tools</a>. </p> </important>
            action_group_executor (capo_bedrock_agent.types.action_group_executor.ActionGroupExecutor, optional): <p>The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action or the custom control method for handling the information elicited from the user.</p>
            api_schema (capo_bedrock_agent.types.api_schema.APISchema, optional): <p>Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html">Action group OpenAPI schemas</a>.</p>
            action_group_state (capo_bedrock_agent.types.action_group_state.ActionGroupState, optional): <p>Specifies whether the action group is available for the agent to invoke or not when sending an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html">InvokeAgent</a> request.</p>
            function_schema (capo_bedrock_agent.types.function_schema.FunctionSchema, optional): <p>Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_agent_action_group_request.CreateAgentActionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_agent_action_group_response.CreateAgentActionGroupResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent_action_group

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent_action_group.async_create_agent_action_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_agent_action_group_request.CreateAgentActionGroupRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_agent_action_group_request

            return capo_bedrock_agent.types.create_agent_action_group_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_agent_action_group_response.CreateAgentActionGroupResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_agent_action_group_response

            return capo_bedrock_agent.types.create_agent_action_group_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAgentActionGroup",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.create_agent_action_group_request.CreateAgentActionGroupRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "action_group_name": action_group_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if parent_action_group_signature is not None:
            input_["parent_action_group_signature"] = parent_action_group_signature
        if parent_action_group_signature_params is not None:
            input_["parent_action_group_signature_params"] = (
                parent_action_group_signature_params
            )
        if action_group_executor is not None:
            input_["action_group_executor"] = action_group_executor
        if api_schema is not None:
            input_["api_schema"] = api_schema
        if action_group_state is not None:
            input_["action_group_state"] = action_group_state
        if function_schema is not None:
            input_["function_schema"] = function_schema

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent_action_group(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        action_group_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        skip_resource_in_use_check: Optional[bool] = None,
    ) -> "capo_bedrock_agent.types.delete_agent_action_group_response.DeleteAgentActionGroupResponse":
        """<p>Deletes an action group in an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent that the action group belongs to.</p>
            agent_version (str): <p>The version of the agent that the action group belongs to.</p>
            action_group_id (str): <p>The unique identifier of the action group to delete.</p>
            skip_resource_in_use_check (bool, optional): <p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_agent_action_group_request.DeleteAgentActionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_agent_action_group_response.DeleteAgentActionGroupResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_action_group

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_action_group.async_delete_agent_action_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentActionGroup")
        )
        input_: capo_bedrock_agent.types.delete_agent_action_group_request.DeleteAgentActionGroupRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "action_group_id": action_group_id,
        }
        if skip_resource_in_use_check is not None:
            input_["skip_resource_in_use_check"] = skip_resource_in_use_check

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_action_group(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        action_group_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_action_group_response.GetAgentActionGroupResponse":
        """<p>Gets information about an action group for an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent that the action group belongs to.</p>
            agent_version (str): <p>The version of the agent that the action group belongs to.</p>
            action_group_id (str): <p>The unique identifier of the action group for which to get information.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_action_group_request.GetAgentActionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_action_group_response.GetAgentActionGroupResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_action_group

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_action_group.async_get_agent_action_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_agent_action_group_response.GetAgentActionGroupResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_agent_action_group_response

            return capo_bedrock_agent.types.get_agent_action_group_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgentActionGroup", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_agent_action_group_request.GetAgentActionGroupRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "action_group_id": action_group_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_action_groups(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_agent_action_groups_response.ListAgentActionGroupsResponse":
        """<p>Lists the action groups for an agent and information about each one.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            agent_version (str): <p>The version of the agent.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agent_action_groups_request.ListAgentActionGroupsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agent_action_groups_response.ListAgentActionGroupsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_action_groups

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_action_groups.async_list_agent_action_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentActionGroups")
        )
        input_: capo_bedrock_agent.types.list_agent_action_groups_request.ListAgentActionGroupsRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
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

    async def iter_list_agent_action_groups(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.action_group_summary.ActionGroupSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_action_groups(
                agent_id=agent_id,
                agent_version=agent_version,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("action_group_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_agent_action_group(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        action_group_id: "capo_bedrock_agent.types.id.Id",
        action_group_name: "capo_bedrock_agent.types.name.Name",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        parent_action_group_signature: Optional[
            "capo_bedrock_agent.types.action_group_signature.ActionGroupSignature"
        ] = None,
        parent_action_group_signature_params: Optional[
            "capo_bedrock_agent.types.action_group_signature_params.ActionGroupSignatureParams"
        ] = None,
        action_group_executor: Optional[
            "capo_bedrock_agent.types.action_group_executor.ActionGroupExecutor"
        ] = None,
        action_group_state: Optional[
            "capo_bedrock_agent.types.action_group_state.ActionGroupState"
        ] = None,
        api_schema: Optional["capo_bedrock_agent.types.api_schema.APISchema"] = None,
        function_schema: Optional[
            "capo_bedrock_agent.types.function_schema.FunctionSchema"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_agent_action_group_response.UpdateAgentActionGroupResponse":
        """<p>Updates the configuration for an action group for an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent for which to update the action group.</p>
            agent_version (str): <p>The unique identifier of the agent version for which to update the action group.</p>
            action_group_id (str): <p>The unique identifier of the action group.</p>
            action_group_name (str): <p>Specifies a new name for the action group.</p>
            description (str, optional): <p>Specifies a new name for the action group.</p>
            parent_action_group_signature (capo_bedrock_agent.types.action_group_signature.ActionGroupSignature, optional): <p>Update the built-in or computer use action for this action group. If you specify a value, you must leave the <code>description</code>, <code>apiSchema</code>, and <code>actionGroupExecutor</code> fields empty for this action group. </p> <ul> <li> <p>To allow your agent to request the user for additional information when trying to complete a task, set this field to <code>AMAZON.UserInput</code>. </p> </li> <li> <p>To allow your agent to generate, run, and troubleshoot code when trying to complete a task, set this field to <code>AMAZON.CodeInterpreter</code>.</p> </li> <li> <p>To allow your agent to use an Anthropic computer use tool, specify one of the following values. </p> <important> <p> Computer use is a new Anthropic Claude model capability (in beta) available with Anthropic Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. When operating computer use functionality, we recommend taking additional security precautions, such as executing computer actions in virtual environments with restricted data access and limited internet connectivity. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html">Configure an Amazon Bedrock Agent to complete tasks with computer use tools</a>. </p> </important> <ul> <li> <p> <code>ANTHROPIC.Computer</code> - Gives the agent permission to use the mouse and keyboard and take screenshots.</p> </li> <li> <p> <code>ANTHROPIC.TextEditor</code> - Gives the agent permission to view, create and edit files.</p> </li> <li> <p> <code>ANTHROPIC.Bash</code> - Gives the agent permission to run commands in a bash shell.</p> </li> </ul> </li> </ul> <p>During orchestration, if your agent determines that it needs to invoke an API in an action group, but doesn't have enough information to complete the API request, it will invoke this action group instead and return an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_Observation.html">Observation</a> reprompting the user for more information.</p>
            parent_action_group_signature_params (dict[str, str], optional): <p>The configuration settings for a computer use action.</p> <important> <p> Computer use is a new Anthropic Claude model capability (in beta) available with Claude 3.7 Sonnet and Claude 3.5 Sonnet v2 only. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-computer-use.html">Configure an Amazon Bedrock Agent to complete tasks with computer use tools</a>. </p> </important>
            action_group_executor (capo_bedrock_agent.types.action_group_executor.ActionGroupExecutor, optional): <p>The Amazon Resource Name (ARN) of the Lambda function containing the business logic that is carried out upon invoking the action.</p>
            action_group_state (capo_bedrock_agent.types.action_group_state.ActionGroupState, optional): <p>Specifies whether the action group is available for the agent to invoke or not when sending an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html">InvokeAgent</a> request.</p>
            api_schema (capo_bedrock_agent.types.api_schema.APISchema, optional): <p>Contains either details about the S3 object containing the OpenAPI schema for the action group or the JSON or YAML-formatted payload defining the schema. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-api-schema.html">Action group OpenAPI schemas</a>.</p>
            function_schema (capo_bedrock_agent.types.function_schema.FunctionSchema, optional): <p>Contains details about the function schema for the action group or the JSON or YAML-formatted payload defining the schema.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_agent_action_group_request.UpdateAgentActionGroupRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_agent_action_group_response.UpdateAgentActionGroupResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_action_group

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_action_group.async_update_agent_action_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_agent_action_group_request.UpdateAgentActionGroupRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_action_group_request

            return capo_bedrock_agent.types.update_agent_action_group_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_agent_action_group_response.UpdateAgentActionGroupResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_action_group_response

            return capo_bedrock_agent.types.update_agent_action_group_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAgentActionGroup",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.update_agent_action_group_request.UpdateAgentActionGroupRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "action_group_id": action_group_id,
            "action_group_name": action_group_name,
        }
        if description is not None:
            input_["description"] = description
        if parent_action_group_signature is not None:
            input_["parent_action_group_signature"] = parent_action_group_signature
        if parent_action_group_signature_params is not None:
            input_["parent_action_group_signature_params"] = (
                parent_action_group_signature_params
            )
        if action_group_executor is not None:
            input_["action_group_executor"] = action_group_executor
        if action_group_state is not None:
            input_["action_group_state"] = action_group_state
        if api_schema is not None:
            input_["api_schema"] = api_schema
        if function_schema is not None:
            input_["function_schema"] = function_schema

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_agent_collaborator(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        agent_descriptor: "capo_bedrock_agent.types.agent_descriptor.AgentDescriptor",
        collaborator_name: "capo_bedrock_agent.types.name.Name",
        collaboration_instruction: "capo_bedrock_agent.types.collaboration_instruction.CollaborationInstruction",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        relay_conversation_history: Optional[
            "capo_bedrock_agent.types.relay_conversation_history.RelayConversationHistory"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agent.types.associate_agent_collaborator_response.AssociateAgentCollaboratorResponse":
        """<p>Makes an agent a collaborator for another agent.</p>

        Args:
            agent_id (str): <p>The agent's ID.</p>
            agent_version (str): <p>An agent version.</p>
            agent_descriptor (capo_bedrock_agent.types.agent_descriptor.AgentDescriptor): <p>The alias of the collaborator agent.</p>
            collaborator_name (str): <p>A name for the collaborator.</p>
            collaboration_instruction (str): <p>Instruction for the collaborator.</p>
            relay_conversation_history (capo_bedrock_agent.types.relay_conversation_history.RelayConversationHistory, optional): <p>A relay conversation history for the collaborator.</p>
            client_token (str, optional): <p>A client token.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.associate_agent_collaborator_request.AssociateAgentCollaboratorRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.associate_agent_collaborator_response.AssociateAgentCollaboratorResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.associate_agent_collaborator

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.associate_agent_collaborator.async_associate_agent_collaborator(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.associate_agent_collaborator_request.AssociateAgentCollaboratorRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.associate_agent_collaborator_request

            return capo_bedrock_agent.types.associate_agent_collaborator_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.associate_agent_collaborator_response.AssociateAgentCollaboratorResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.associate_agent_collaborator_response

            return capo_bedrock_agent.types.associate_agent_collaborator_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AssociateAgentCollaborator",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.associate_agent_collaborator_request.AssociateAgentCollaboratorRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "agent_descriptor": agent_descriptor,
            "collaborator_name": collaborator_name,
            "collaboration_instruction": collaboration_instruction,
        }
        if relay_conversation_history is not None:
            input_["relay_conversation_history"] = relay_conversation_history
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

    async def disassociate_agent_collaborator(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        collaborator_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.disassociate_agent_collaborator_response.DisassociateAgentCollaboratorResponse":
        """<p>Disassociates an agent collaborator.</p>

        Args:
            agent_id (str): <p>An agent ID.</p>
            agent_version (str): <p>The agent's version.</p>
            collaborator_id (str): <p>The collaborator's ID.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.disassociate_agent_collaborator_request.DisassociateAgentCollaboratorRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.disassociate_agent_collaborator_response.DisassociateAgentCollaboratorResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.disassociate_agent_collaborator

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.disassociate_agent_collaborator.async_disassociate_agent_collaborator(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAgentCollaborator")
        )
        input_: capo_bedrock_agent.types.disassociate_agent_collaborator_request.DisassociateAgentCollaboratorRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "collaborator_id": collaborator_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_collaborator(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        collaborator_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_collaborator_response.GetAgentCollaboratorResponse":
        """<p>Retrieves information about an agent's collaborator.</p>

        Args:
            agent_id (str): <p>The agent's ID.</p>
            agent_version (str): <p>The agent's version.</p>
            collaborator_id (str): <p>The collaborator's ID.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_collaborator_request.GetAgentCollaboratorRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_collaborator_response.GetAgentCollaboratorResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_collaborator

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_collaborator.async_get_agent_collaborator(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_agent_collaborator_response.GetAgentCollaboratorResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_agent_collaborator_response

            return capo_bedrock_agent.types.get_agent_collaborator_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgentCollaborator", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_agent_collaborator_request.GetAgentCollaboratorRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "collaborator_id": collaborator_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_collaborators(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_agent_collaborators_response.ListAgentCollaboratorsResponse":
        """<p>Retrieve a list of an agent's collaborators.</p>

        Args:
            agent_id (str): <p>The agent's ID.</p>
            agent_version (str): <p>The agent's version.</p>
            max_results (int, optional): <p>The maximum number of agent collaborators to return in one page of results.</p>
            next_token (str, optional): <p>Specify the pagination token from a previous request to retrieve the next page of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agent_collaborators_request.ListAgentCollaboratorsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agent_collaborators_response.ListAgentCollaboratorsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_collaborators

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_collaborators.async_list_agent_collaborators(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.list_agent_collaborators_response.ListAgentCollaboratorsResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.list_agent_collaborators_response

            return capo_bedrock_agent.types.list_agent_collaborators_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListAgentCollaborators", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.list_agent_collaborators_request.ListAgentCollaboratorsRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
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

    async def iter_list_agent_collaborators(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.agent_collaborator_summary.AgentCollaboratorSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_collaborators(
                agent_id=agent_id,
                agent_version=agent_version,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agent_collaborator_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_agent_collaborator(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        collaborator_id: "capo_bedrock_agent.types.id.Id",
        agent_descriptor: "capo_bedrock_agent.types.agent_descriptor.AgentDescriptor",
        collaborator_name: "capo_bedrock_agent.types.name.Name",
        collaboration_instruction: "capo_bedrock_agent.types.collaboration_instruction.CollaborationInstruction",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        relay_conversation_history: Optional[
            "capo_bedrock_agent.types.relay_conversation_history.RelayConversationHistory"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_agent_collaborator_response.UpdateAgentCollaboratorResponse":
        """<p>Updates an agent's collaborator.</p>

        Args:
            agent_id (str): <p>The agent's ID.</p>
            agent_version (str): <p>The agent's version.</p>
            collaborator_id (str): <p>The collaborator's ID.</p>
            agent_descriptor (capo_bedrock_agent.types.agent_descriptor.AgentDescriptor): <p>An agent descriptor for the agent collaborator.</p>
            collaborator_name (str): <p>The collaborator's name.</p>
            collaboration_instruction (str): <p>Instruction for the collaborator.</p>
            relay_conversation_history (capo_bedrock_agent.types.relay_conversation_history.RelayConversationHistory, optional): <p>A relay conversation history for the collaborator.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_agent_collaborator_request.UpdateAgentCollaboratorRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_agent_collaborator_response.UpdateAgentCollaboratorResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_collaborator

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_collaborator.async_update_agent_collaborator(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_agent_collaborator_request.UpdateAgentCollaboratorRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_collaborator_request

            return capo_bedrock_agent.types.update_agent_collaborator_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_agent_collaborator_response.UpdateAgentCollaboratorResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_collaborator_response

            return capo_bedrock_agent.types.update_agent_collaborator_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAgentCollaborator",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.update_agent_collaborator_request.UpdateAgentCollaboratorRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "collaborator_id": collaborator_id,
            "agent_descriptor": agent_descriptor,
            "collaborator_name": collaborator_name,
            "collaboration_instruction": collaboration_instruction,
        }
        if relay_conversation_history is not None:
            input_["relay_conversation_history"] = relay_conversation_history

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agent(
        self,
        agent_name: "capo_bedrock_agent.types.name.Name",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        instruction: Optional[
            "capo_bedrock_agent.types.instruction.Instruction"
        ] = None,
        foundation_model: Optional[
            "capo_bedrock_agent.types.model_identifier.ModelIdentifier"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        orchestration_type: Optional[
            "capo_bedrock_agent.types.orchestration_type.OrchestrationType"
        ] = None,
        custom_orchestration: Optional[
            "capo_bedrock_agent.types.custom_orchestration.CustomOrchestration"
        ] = None,
        idle_session_ttl_in_seconds: Optional[
            "capo_bedrock_agent.types.session_ttl.SessionTTL"
        ] = None,
        agent_resource_role_arn: Optional[
            "capo_bedrock_agent.types.agent_role_arn.AgentRoleArn"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
        prompt_override_configuration: Optional[
            "capo_bedrock_agent.types.prompt_override_configuration.PromptOverrideConfiguration"
        ] = None,
        guardrail_configuration: Optional[
            "capo_bedrock_agent.types.guardrail_configuration.GuardrailConfiguration"
        ] = None,
        memory_configuration: Optional[
            "capo_bedrock_agent.types.memory_configuration.MemoryConfiguration"
        ] = None,
        agent_collaboration: Optional[
            "capo_bedrock_agent.types.agent_collaboration.AgentCollaboration"
        ] = None,
    ) -> "capo_bedrock_agent.types.create_agent_response.CreateAgentResponse":
        """<note> <p>Amazon Bedrock Agents (now Amazon Bedrock Agents Classic) is no longer open to new customers. For capabilities similar to Bedrock Agents Classic, explore Amazon Bedrock AgentCore. Existing customers can continue to use the service as normal. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html">Amazon Bedrock Agents Classic availability change</a>.</p> </note> <p>Creates an agent that orchestrates interactions between foundation models, data sources, software applications, user conversations, and APIs to carry out tasks to help customers.</p> <ul> <li> <p>Specify the following fields for security purposes.</p> <ul> <li> <p> <code>agentResourceRoleArn</code> – The Amazon Resource Name (ARN) of the role with permissions to invoke API operations on an agent.</p> </li> <li> <p>(Optional) <code>customerEncryptionKeyArn</code> – The Amazon Resource Name (ARN) of a KMS key to encrypt the creation of the agent.</p> </li> <li> <p>(Optional) <code>idleSessionTTLinSeconds</code> – Specify the number of seconds for which the agent should maintain session information. After this time expires, the subsequent <code>InvokeAgent</code> request begins a new session.</p> </li> </ul> </li> <li> <p>To enable your agent to retain conversational context across multiple sessions, include a <code>memoryConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/agents-configure-memory.html">Configure memory</a>.</p> </li> <li> <p>To override the default prompt behavior for agent orchestration and to use advanced prompts, include a <code>promptOverrideConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html">Advanced prompts</a>.</p> </li> <li> <p>If your agent fails to be created, the response returns a list of <code>failureReasons</code> alongside a list of <code>recommendedActions</code> for you to troubleshoot.</p> </li> <li> <p>The agent instructions will not be honored if your agent has only one knowledge base, uses default prompts, has no action group, and user input is disabled.</p> </li> </ul>

        Args:
            agent_name (str): <p>A name for the agent that you create.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            instruction (str, optional): <p>Instructions that tell the agent what it should do and how it should interact with users.</p>
            foundation_model (str, optional): <p>The identifier for the model that you want to be used for orchestration by the agent you create.</p> <p>The <code>modelId</code> to provide depends on the type of model or throughput that you use:</p> <ul> <li> <p>If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns">Amazon Bedrock base model IDs (on-demand throughput)</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html">Supported Regions and models for cross-region inference</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html">Run inference using a Provisioned Throughput</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html">Use a custom model in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use an <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html">imported model</a>, specify the ARN of the imported model. You can get the model ARN from a successful call to <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html">CreateModelImportJob</a> or from the Imported models page in the Amazon Bedrock console.</p> </li> </ul>
            description (str, optional): <p>A description of the agent.</p>
            orchestration_type (capo_bedrock_agent.types.orchestration_type.OrchestrationType, optional): <p> Specifies the type of orchestration strategy for the agent. This is set to <code>DEFAULT</code> orchestration type, by default. </p>
            custom_orchestration (capo_bedrock_agent.types.custom_orchestration.CustomOrchestration, optional): <p> Contains details of the custom orchestration configured for the agent. </p>
            idle_session_ttl_in_seconds (int, optional): <p>The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.</p> <p>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout.</p>
            agent_resource_role_arn (str, optional): <p>The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key with which to encrypt the agent.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the agent.</p>
            prompt_override_configuration (capo_bedrock_agent.types.prompt_override_configuration.PromptOverrideConfiguration, optional): <p>Contains configurations to override prompts in different parts of an agent sequence. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html">Advanced prompts</a>.</p>
            guardrail_configuration (capo_bedrock_agent.types.guardrail_configuration.GuardrailConfiguration, optional): <p>The unique Guardrail configuration assigned to the agent when it is created.</p>
            memory_configuration (capo_bedrock_agent.types.memory_configuration.MemoryConfiguration, optional): <p> Contains the details of the memory configured for the agent.</p>
            agent_collaboration (capo_bedrock_agent.types.agent_collaboration.AgentCollaboration, optional): <p>The agent's collaboration role.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_agent_request.CreateAgentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_agent_response.CreateAgentResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent.async_create_agent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_agent_request.CreateAgentRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_agent_request

            return capo_bedrock_agent.types.create_agent_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_agent_response.CreateAgentResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_agent_response

            return capo_bedrock_agent.types.create_agent_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateAgent", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.create_agent_request.CreateAgentRequest = {
            "agent_name": agent_name
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if instruction is not None:
            input_["instruction"] = instruction
        if foundation_model is not None:
            input_["foundation_model"] = foundation_model
        if description is not None:
            input_["description"] = description
        if orchestration_type is not None:
            input_["orchestration_type"] = orchestration_type
        if custom_orchestration is not None:
            input_["custom_orchestration"] = custom_orchestration
        if idle_session_ttl_in_seconds is not None:
            input_["idle_session_ttl_in_seconds"] = idle_session_ttl_in_seconds
        if agent_resource_role_arn is not None:
            input_["agent_resource_role_arn"] = agent_resource_role_arn
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if tags is not None:
            input_["tags"] = tags
        if prompt_override_configuration is not None:
            input_["prompt_override_configuration"] = prompt_override_configuration
        if guardrail_configuration is not None:
            input_["guardrail_configuration"] = guardrail_configuration
        if memory_configuration is not None:
            input_["memory_configuration"] = memory_configuration
        if agent_collaboration is not None:
            input_["agent_collaboration"] = agent_collaboration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        skip_resource_in_use_check: Optional[bool] = None,
    ) -> "capo_bedrock_agent.types.delete_agent_response.DeleteAgentResponse":
        """<p>Deletes an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent to delete.</p>
            skip_resource_in_use_check (bool, optional): <p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_agent_request.DeleteAgentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_agent_response.DeleteAgentResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent.async_delete_agent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgent")
        )
        input_: capo_bedrock_agent.types.delete_agent_request.DeleteAgentRequest = {
            "agent_id": agent_id
        }
        if skip_resource_in_use_check is not None:
            input_["skip_resource_in_use_check"] = skip_resource_in_use_check

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_response.GetAgentResponse":
        """<p>Gets information about an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_request.GetAgentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_response.GetAgentResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent.async_get_agent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_agent_response.GetAgentResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_agent_response

            return capo_bedrock_agent.types.get_agent_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgent", redact_output=_redact_output)
        )
        input_: capo_bedrock_agent.types.get_agent_request.GetAgentRequest = {
            "agent_id": agent_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agents(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_agents_response.ListAgentsResponse":
        """<p>Lists the agents belonging to an account and information about each agent.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agents_request.ListAgentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agents_response.ListAgentsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agents

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agents.async_list_agents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgents")
        )
        input_: capo_bedrock_agent.types.list_agents_request.ListAgentsRequest = {}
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

    async def iter_list_agents(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.agent_summary.AgentSummary]":
        _token = next_token
        while True:
            _response = await self.list_agents(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agent_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def prepare_agent(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.prepare_agent_response.PrepareAgentResponse":
        """<p>Creates a <code>DRAFT</code> version of the agent that can be used for internal testing.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent for which to create a <code>DRAFT</code> version.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.prepare_agent_request.PrepareAgentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.prepare_agent_response.PrepareAgentResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.prepare_agent

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.prepare_agent.async_prepare_agent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PrepareAgent")
        )
        input_: capo_bedrock_agent.types.prepare_agent_request.PrepareAgentRequest = {
            "agent_id": agent_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_agent(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        agent_name: "capo_bedrock_agent.types.name.Name",
        agent_resource_role_arn: "capo_bedrock_agent.types.agent_role_arn.AgentRoleArn",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        instruction: Optional[
            "capo_bedrock_agent.types.instruction.Instruction"
        ] = None,
        foundation_model: Optional[
            "capo_bedrock_agent.types.model_identifier.ModelIdentifier"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        orchestration_type: Optional[
            "capo_bedrock_agent.types.orchestration_type.OrchestrationType"
        ] = None,
        custom_orchestration: Optional[
            "capo_bedrock_agent.types.custom_orchestration.CustomOrchestration"
        ] = None,
        idle_session_ttl_in_seconds: Optional[
            "capo_bedrock_agent.types.session_ttl.SessionTTL"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        prompt_override_configuration: Optional[
            "capo_bedrock_agent.types.prompt_override_configuration.PromptOverrideConfiguration"
        ] = None,
        guardrail_configuration: Optional[
            "capo_bedrock_agent.types.guardrail_configuration.GuardrailConfiguration"
        ] = None,
        memory_configuration: Optional[
            "capo_bedrock_agent.types.memory_configuration.MemoryConfiguration"
        ] = None,
        agent_collaboration: Optional[
            "capo_bedrock_agent.types.agent_collaboration.AgentCollaboration"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_agent_response.UpdateAgentResponse":
        """<p>Updates the configuration of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            agent_name (str): <p>Specifies a new name for the agent.</p>
            instruction (str, optional): <p>Specifies new instructions that tell the agent what it should do and how it should interact with users.</p>
            foundation_model (str, optional): <p>The identifier for the model that you want to be used for orchestration by the agent you create.</p> <p>The <code>modelId</code> to provide depends on the type of model or throughput that you use:</p> <ul> <li> <p>If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns">Amazon Bedrock base model IDs (on-demand throughput)</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html">Supported Regions and models for cross-region inference</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html">Run inference using a Provisioned Throughput</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html">Use a custom model in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p> </li> <li> <p>If you use an <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html">imported model</a>, specify the ARN of the imported model. You can get the model ARN from a successful call to <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html">CreateModelImportJob</a> or from the Imported models page in the Amazon Bedrock console.</p> </li> </ul>
            description (str, optional): <p>Specifies a new description of the agent.</p>
            orchestration_type (capo_bedrock_agent.types.orchestration_type.OrchestrationType, optional): <p> Specifies the type of orchestration strategy for the agent. This is set to <code>DEFAULT</code> orchestration type, by default. </p>
            custom_orchestration (capo_bedrock_agent.types.custom_orchestration.CustomOrchestration, optional): <p> Contains details of the custom orchestration configured for the agent. </p>
            idle_session_ttl_in_seconds (int, optional): <p>The number of seconds for which Amazon Bedrock keeps information about a user's conversation with the agent.</p> <p>A user interaction remains active for the amount of time specified. If no conversation occurs during this time, the session expires and Amazon Bedrock deletes any data provided before the timeout.</p>
            agent_resource_role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the agent.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key with which to encrypt the agent.</p>
            prompt_override_configuration (capo_bedrock_agent.types.prompt_override_configuration.PromptOverrideConfiguration, optional): <p>Contains configurations to override prompts in different parts of an agent sequence. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/advanced-prompts.html">Advanced prompts</a>.</p>
            guardrail_configuration (capo_bedrock_agent.types.guardrail_configuration.GuardrailConfiguration, optional): <p>The unique Guardrail configuration assigned to the agent when it is updated.</p>
            memory_configuration (capo_bedrock_agent.types.memory_configuration.MemoryConfiguration, optional): <p>Specifies the new memory configuration for the agent. </p>
            agent_collaboration (capo_bedrock_agent.types.agent_collaboration.AgentCollaboration, optional): <p>The agent's collaboration role.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_agent_request.UpdateAgentRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_agent_response.UpdateAgentResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent.async_update_agent(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_agent_request.UpdateAgentRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_request

            return capo_bedrock_agent.types.update_agent_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_agent_response.UpdateAgentResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_agent_response

            return capo_bedrock_agent.types.update_agent_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateAgent", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.update_agent_request.UpdateAgentRequest = {
            "agent_id": agent_id,
            "agent_name": agent_name,
            "agent_resource_role_arn": agent_resource_role_arn,
        }
        if instruction is not None:
            input_["instruction"] = instruction
        if foundation_model is not None:
            input_["foundation_model"] = foundation_model
        if description is not None:
            input_["description"] = description
        if orchestration_type is not None:
            input_["orchestration_type"] = orchestration_type
        if custom_orchestration is not None:
            input_["custom_orchestration"] = custom_orchestration
        if idle_session_ttl_in_seconds is not None:
            input_["idle_session_ttl_in_seconds"] = idle_session_ttl_in_seconds
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if prompt_override_configuration is not None:
            input_["prompt_override_configuration"] = prompt_override_configuration
        if guardrail_configuration is not None:
            input_["guardrail_configuration"] = guardrail_configuration
        if memory_configuration is not None:
            input_["memory_configuration"] = memory_configuration
        if agent_collaboration is not None:
            input_["agent_collaboration"] = agent_collaboration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agent_alias(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_alias_name: "capo_bedrock_agent.types.name.Name",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        routing_configuration: Optional[
            "capo_bedrock_agent.types.agent_alias_routing_configuration.AgentAliasRoutingConfiguration"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> (
        "capo_bedrock_agent.types.create_agent_alias_response.CreateAgentAliasResponse"
    ):
        """<p>Creates an alias of an agent that can be used to deploy the agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            agent_alias_name (str): <p>The name of the alias.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            description (str, optional): <p>A description of the alias of the agent.</p>
            routing_configuration (list[capo_bedrock_agent.types.agent_alias_routing_configuration_list_item.AgentAliasRoutingConfigurationListItem], optional): <p>Contains details about the routing configuration of the alias.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the alias of the agent.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_agent_alias_request.CreateAgentAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_agent_alias_response.CreateAgentAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_agent_alias.async_create_agent_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAgentAlias")
        )
        input_: capo_bedrock_agent.types.create_agent_alias_request.CreateAgentAliasRequest = {
            "agent_id": agent_id,
            "agent_alias_name": agent_alias_name,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if routing_configuration is not None:
            input_["routing_configuration"] = routing_configuration
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent_alias(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_alias_id: "capo_bedrock_agent.types.agent_alias_id.AgentAliasId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> (
        "capo_bedrock_agent.types.delete_agent_alias_response.DeleteAgentAliasResponse"
    ):
        """<p>Deletes an alias of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent that the alias belongs to.</p>
            agent_alias_id (str): <p>The unique identifier of the alias to delete.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_agent_alias_request.DeleteAgentAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_agent_alias_response.DeleteAgentAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_alias.async_delete_agent_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentAlias")
        )
        input_: capo_bedrock_agent.types.delete_agent_alias_request.DeleteAgentAliasRequest = {
            "agent_id": agent_id,
            "agent_alias_id": agent_alias_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_alias(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_alias_id: "capo_bedrock_agent.types.agent_alias_id.AgentAliasId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_alias_response.GetAgentAliasResponse":
        """<p>Gets information about an alias of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent to which the alias to get information belongs.</p>
            agent_alias_id (str): <p>The unique identifier of the alias for which to get information.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_alias_request.GetAgentAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_alias_response.GetAgentAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_alias.async_get_agent_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgentAlias")
        )
        input_: capo_bedrock_agent.types.get_agent_alias_request.GetAgentAliasRequest = {
            "agent_id": agent_id,
            "agent_alias_id": agent_alias_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_aliases(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> (
        "capo_bedrock_agent.types.list_agent_aliases_response.ListAgentAliasesResponse"
    ):
        """<p>Lists the aliases of an agent and information about each one.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agent_aliases_request.ListAgentAliasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agent_aliases_response.ListAgentAliasesResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_aliases

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_aliases.async_list_agent_aliases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentAliases")
        )
        input_: capo_bedrock_agent.types.list_agent_aliases_request.ListAgentAliasesRequest = {
            "agent_id": agent_id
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

    async def iter_list_agent_aliases(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_bedrock_agent.types.agent_alias_summary.AgentAliasSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_agent_aliases(
                agent_id=agent_id,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agent_alias_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_agent_alias(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_alias_id: "capo_bedrock_agent.types.agent_alias_id.AgentAliasId",
        *,
        agent_alias_name: "capo_bedrock_agent.types.name.Name",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        routing_configuration: Optional[
            "capo_bedrock_agent.types.agent_alias_routing_configuration.AgentAliasRoutingConfiguration"
        ] = None,
        alias_invocation_state: Optional[
            "capo_bedrock_agent.types.alias_invocation_state.AliasInvocationState"
        ] = None,
    ) -> (
        "capo_bedrock_agent.types.update_agent_alias_response.UpdateAgentAliasResponse"
    ):
        """<p>Updates configurations for an alias of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            agent_alias_id (str): <p>The unique identifier of the alias.</p>
            agent_alias_name (str): <p>Specifies a new name for the alias.</p>
            description (str, optional): <p>Specifies a new description for the alias.</p>
            routing_configuration (list[capo_bedrock_agent.types.agent_alias_routing_configuration_list_item.AgentAliasRoutingConfigurationListItem], optional): <p>Contains details about the routing configuration of the alias.</p>
            alias_invocation_state (capo_bedrock_agent.types.alias_invocation_state.AliasInvocationState, optional): <p>The invocation state for the agent alias. To pause the agent alias, set the value to <code>REJECT_INVOCATIONS</code>. To start the agent alias running again, set the value to <code>ACCEPT_INVOCATIONS</code>. Use the <code>GetAgentAlias</code>, or <code>ListAgentAliases</code>, operation to get the invocation state of an agent alias.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_agent_alias_request.UpdateAgentAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_agent_alias_response.UpdateAgentAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_alias.async_update_agent_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAgentAlias")
        )
        input_: capo_bedrock_agent.types.update_agent_alias_request.UpdateAgentAliasRequest = {
            "agent_id": agent_id,
            "agent_alias_id": agent_alias_id,
            "agent_alias_name": agent_alias_name,
        }
        if description is not None:
            input_["description"] = description
        if routing_configuration is not None:
            input_["routing_configuration"] = routing_configuration
        if alias_invocation_state is not None:
            input_["alias_invocation_state"] = alias_invocation_state

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_data_source(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        name: "capo_bedrock_agent.types.name.Name",
        *,
        data_source_configuration: "capo_bedrock_agent.types.data_source_configuration.DataSourceConfiguration",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        data_deletion_policy: Optional[
            "capo_bedrock_agent.types.data_deletion_policy.DataDeletionPolicy"
        ] = None,
        server_side_encryption_configuration: Optional[
            "capo_bedrock_agent.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration"
        ] = None,
        vector_ingestion_configuration: Optional[
            "capo_bedrock_agent.types.vector_ingestion_configuration.VectorIngestionConfiguration"
        ] = None,
    ) -> (
        "capo_bedrock_agent.types.create_data_source_response.CreateDataSourceResponse"
    ):
        """<p>Connects a knowledge base to a data source. You specify the configuration for the specific data source service in the <code>dataSourceConfiguration</code> field.</p> <important> <p>You can't change the <code>chunkingConfiguration</code> after you create the data source connector.</p> </important>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to which to add the data source.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            name (str): <p>The name of the data source.</p>
            description (str, optional): <p>A description of the data source.</p>
            data_source_configuration (capo_bedrock_agent.types.data_source_configuration.DataSourceConfiguration): <p>The connection configuration for the data source.</p>
            data_deletion_policy (capo_bedrock_agent.types.data_deletion_policy.DataDeletionPolicy, optional): <p>The data deletion policy for the data source.</p> <p>You can set the data deletion policy to:</p> <ul> <li> <p>DELETE: Deletes all data from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source resource. Note that the <b>vector store itself is not deleted</b>, only the data. This flag is ignored if an Amazon Web Services account is deleted.</p> </li> <li> <p>RETAIN: Retains all data from your data source that’s converted into vector embeddings upon deletion of a knowledge base or data source resource. Note that the <b>vector store itself is not deleted</b> if you delete a knowledge base or data source resource.</p> </li> </ul> <note> <p>For managed knowledge bases, the only supported option is <code>DELETE</code>, which is also the default.</p> </note>
            server_side_encryption_configuration (capo_bedrock_agent.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration, optional): <p>Contains details about the server-side encryption for the data source.</p>
            vector_ingestion_configuration (capo_bedrock_agent.types.vector_ingestion_configuration.VectorIngestionConfiguration, optional): <p>Contains details about how to ingest the documents in the data source.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_data_source_request.CreateDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_data_source_response.CreateDataSourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_data_source

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_data_source.async_create_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_data_source_request.CreateDataSourceRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_data_source_request

            return (
                capo_bedrock_agent.types.create_data_source_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_data_source_response.CreateDataSourceResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_data_source_response

            return (
                capo_bedrock_agent.types.create_data_source_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateDataSource",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.create_data_source_request.CreateDataSourceRequest = {
            "knowledge_base_id": knowledge_base_id,
            "name": name,
            "data_source_configuration": data_source_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if data_deletion_policy is not None:
            input_["data_deletion_policy"] = data_deletion_policy
        if server_side_encryption_configuration is not None:
            input_["server_side_encryption_configuration"] = (
                server_side_encryption_configuration
            )
        if vector_ingestion_configuration is not None:
            input_["vector_ingestion_configuration"] = vector_ingestion_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_data_source(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> (
        "capo_bedrock_agent.types.delete_data_source_response.DeleteDataSourceResponse"
    ):
        """<p>Deletes a data source from a knowledge base.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base from which to delete the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source to delete.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_data_source_request.DeleteDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_data_source_response.DeleteDataSourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_data_source

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_data_source.async_delete_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteDataSource")
        )
        input_: capo_bedrock_agent.types.delete_data_source_request.DeleteDataSourceRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_data_source(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_data_source_response.GetDataSourceResponse":
        """<p>Gets information about a data source.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_data_source_request.GetDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_data_source_response.GetDataSourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_data_source

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_data_source.async_get_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_data_source_response.GetDataSourceResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_data_source_response

            return capo_bedrock_agent.types.get_data_source_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetDataSource", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_data_source_request.GetDataSourceRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_data_sources(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_data_sources_response.ListDataSourcesResponse":
        """<p>Lists the data sources in a knowledge base and information about each one.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for which to return a list of information.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_data_sources_request.ListDataSourcesRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_data_sources_response.ListDataSourcesResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_data_sources

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_data_sources.async_list_data_sources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDataSources")
        )
        input_: capo_bedrock_agent.types.list_data_sources_request.ListDataSourcesRequest = {
            "knowledge_base_id": knowledge_base_id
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

    async def iter_list_data_sources(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> (
        "AsyncIterator[capo_bedrock_agent.types.data_source_summary.DataSourceSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_data_sources(
                knowledge_base_id=knowledge_base_id,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("data_source_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_data_source(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        name: "capo_bedrock_agent.types.name.Name",
        data_source_configuration: "capo_bedrock_agent.types.data_source_configuration.DataSourceConfiguration",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        data_deletion_policy: Optional[
            "capo_bedrock_agent.types.data_deletion_policy.DataDeletionPolicy"
        ] = None,
        server_side_encryption_configuration: Optional[
            "capo_bedrock_agent.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration"
        ] = None,
        vector_ingestion_configuration: Optional[
            "capo_bedrock_agent.types.vector_ingestion_configuration.VectorIngestionConfiguration"
        ] = None,
    ) -> (
        "capo_bedrock_agent.types.update_data_source_response.UpdateDataSourceResponse"
    ):
        """<p>Updates the configurations for a data source connector.</p> <important> <p>You can't change the <code>chunkingConfiguration</code> after you create the data source connector. Specify the existing <code>chunkingConfiguration</code>.</p> </important>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source.</p>
            name (str): <p>Specifies a new name for the data source.</p>
            description (str, optional): <p>Specifies a new description for the data source.</p>
            data_source_configuration (capo_bedrock_agent.types.data_source_configuration.DataSourceConfiguration): <p>The connection configuration for the data source that you want to update.</p>
            data_deletion_policy (capo_bedrock_agent.types.data_deletion_policy.DataDeletionPolicy, optional): <p>The data deletion policy for the data source that you want to update.</p>
            server_side_encryption_configuration (capo_bedrock_agent.types.server_side_encryption_configuration.ServerSideEncryptionConfiguration, optional): <p>Contains details about server-side encryption of the data source.</p>
            vector_ingestion_configuration (capo_bedrock_agent.types.vector_ingestion_configuration.VectorIngestionConfiguration, optional): <p>Contains details about how to ingest the documents in the data source.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_data_source_request.UpdateDataSourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_data_source_response.UpdateDataSourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_data_source

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_data_source.async_update_data_source(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_data_source_request.UpdateDataSourceRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_data_source_request

            return (
                capo_bedrock_agent.types.update_data_source_request._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_data_source_response.UpdateDataSourceResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_data_source_response

            return (
                capo_bedrock_agent.types.update_data_source_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateDataSource",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.update_data_source_request.UpdateDataSourceRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "name": name,
            "data_source_configuration": data_source_configuration,
        }
        if description is not None:
            input_["description"] = description
        if data_deletion_policy is not None:
            input_["data_deletion_policy"] = data_deletion_policy
        if server_side_encryption_configuration is not None:
            input_["server_side_encryption_configuration"] = (
                server_side_encryption_configuration
            )
        if vector_ingestion_configuration is not None:
            input_["vector_ingestion_configuration"] = vector_ingestion_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_flow(
        self,
        name: "capo_bedrock_agent.types.flow_name.FlowName",
        *,
        execution_role_arn: "capo_bedrock_agent.types.flow_execution_role_arn.FlowExecutionRoleArn",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.flow_description.FlowDescription"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        definition: Optional[
            "capo_bedrock_agent.types.flow_definition.FlowDefinition"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_flow_response.CreateFlowResponse":
        """<p>Creates a prompt flow that you can use to send an input through various steps to yield an output. Configure nodes, each of which corresponds to a step of the flow, and create connections between the nodes to create paths to different outputs. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-how-it-works.html">How it works</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-create.html">Create a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>A name for the flow.</p>
            description (str, optional): <p>A description for the flow.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the service role with permissions to create and manage a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html">Create a service role for flows in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key to encrypt the flow.</p>
            definition (capo_bedrock_agent.types.flow_definition.FlowDefinition, optional): <p>A definition of the nodes and connections between nodes in the flow.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html">Tagging resources in Amazon Bedrock</a>.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_flow_request.CreateFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_flow_response.CreateFlowResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow.async_create_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_flow_request.CreateFlowRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_flow_request

            return capo_bedrock_agent.types.create_flow_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_flow_response.CreateFlowResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_flow_response

            return capo_bedrock_agent.types.create_flow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateFlow", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.create_flow_request.CreateFlowRequest = {
            "name": name,
            "execution_role_arn": execution_role_arn,
        }
        if description is not None:
            input_["description"] = description
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if definition is not None:
            input_["definition"] = definition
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

    async def get_flow(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        included_data: Optional[
            "capo_bedrock_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "capo_bedrock_agent.types.get_flow_response.GetFlowResponse":
        """<p>Retrieves information about a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-manage.html">Manage a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow.</p>
            included_data (capo_bedrock_agent.types.included_data.IncludedData, optional): <p>Controls the scope of data returned. Set to <code>METADATA_ONLY</code> to return only resource metadata. Set to <code>ALL_DATA</code> or omit this field to return the full response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_flow_request.GetFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_flow_response.GetFlowResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow.async_get_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_flow_response.GetFlowResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_flow_response

            return capo_bedrock_agent.types.get_flow_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFlow", redact_output=_redact_output)
        )
        input_: capo_bedrock_agent.types.get_flow_request.GetFlowRequest = {
            "flow_identifier": flow_identifier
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

    async def update_flow(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        name: "capo_bedrock_agent.types.flow_name.FlowName",
        execution_role_arn: "capo_bedrock_agent.types.flow_execution_role_arn.FlowExecutionRoleArn",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.flow_description.FlowDescription"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        definition: Optional[
            "capo_bedrock_agent.types.flow_definition.FlowDefinition"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_flow_response.UpdateFlowResponse":
        """<p>Modifies a flow. Include both fields that you want to keep and fields that you want to change. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-how-it-works.html">How it works</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-create.html">Create a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>A name for the flow.</p>
            description (str, optional): <p>A description for the flow.</p>
            execution_role_arn (str): <p>The Amazon Resource Name (ARN) of the service role with permissions to create and manage a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-permissions.html">Create a service role for flows in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key to encrypt the flow.</p>
            definition (capo_bedrock_agent.types.flow_definition.FlowDefinition, optional): <p>A definition of the nodes and the connections between the nodes in the flow.</p>
            flow_identifier (str): <p>The unique identifier of the flow.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_flow_request.UpdateFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_flow_response.UpdateFlowResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_flow

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_flow.async_update_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_flow_request.UpdateFlowRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_flow_request

            return capo_bedrock_agent.types.update_flow_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_flow_response.UpdateFlowResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_flow_response

            return capo_bedrock_agent.types.update_flow_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateFlow", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.update_flow_request.UpdateFlowRequest = {
            "name": name,
            "execution_role_arn": execution_role_arn,
            "flow_identifier": flow_identifier,
        }
        if description is not None:
            input_["description"] = description
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if definition is not None:
            input_["definition"] = definition

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_flow(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        skip_resource_in_use_check: Optional[bool] = None,
    ) -> "capo_bedrock_agent.types.delete_flow_response.DeleteFlowResponse":
        """<p>Deletes a flow.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow.</p>
            skip_resource_in_use_check (bool, optional): <p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_flow_request.DeleteFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_flow_response.DeleteFlowResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow.async_delete_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFlow")
        )
        input_: capo_bedrock_agent.types.delete_flow_request.DeleteFlowRequest = {
            "flow_identifier": flow_identifier
        }
        if skip_resource_in_use_check is not None:
            input_["skip_resource_in_use_check"] = skip_resource_in_use_check

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_flows(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_flows_response.ListFlowsResponse":
        """<p>Returns a list of flows and information about each flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-manage.html">Manage a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_flows_request.ListFlowsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_flows_response.ListFlowsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flows

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flows.async_list_flows(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFlows")
        )
        input_: capo_bedrock_agent.types.list_flows_request.ListFlowsRequest = {}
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

    async def iter_list_flows(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.flow_summary.FlowSummary]":
        _token = next_token
        while True:
            _response = await self.list_flows(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("flow_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def prepare_flow(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.prepare_flow_response.PrepareFlowResponse":
        """<p>Prepares the <code>DRAFT</code> version of a flow so that it can be invoked. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-test.html">Test a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.prepare_flow_request.PrepareFlowRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.prepare_flow_response.PrepareFlowResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.prepare_flow

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.prepare_flow.async_prepare_flow(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PrepareFlow")
        )
        input_: capo_bedrock_agent.types.prepare_flow_request.PrepareFlowRequest = {
            "flow_identifier": flow_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_flow_alias(
        self,
        name: "capo_bedrock_agent.types.name.Name",
        *,
        routing_configuration: "capo_bedrock_agent.types.flow_alias_routing_configuration.FlowAliasRoutingConfiguration",
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        concurrency_configuration: Optional[
            "capo_bedrock_agent.types.flow_alias_concurrency_configuration.FlowAliasConcurrencyConfiguration"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_flow_alias_response.CreateFlowAliasResponse":
        """<p>Creates an alias of a flow for deployment. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>A name for the alias.</p>
            description (str, optional): <p>A description for the alias.</p>
            routing_configuration (list[capo_bedrock_agent.types.flow_alias_routing_configuration_list_item.FlowAliasRoutingConfigurationListItem]): <p>Contains information about the version to which to map the alias.</p>
            concurrency_configuration (capo_bedrock_agent.types.flow_alias_concurrency_configuration.FlowAliasConcurrencyConfiguration, optional): <p>The configuration that specifies how nodes in the flow are executed in parallel.</p>
            flow_identifier (str): <p>The unique identifier of the flow for which to create an alias.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the alias of the flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html">Tagging resources in Amazon Bedrock</a>.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_flow_alias_request.CreateFlowAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_flow_alias_response.CreateFlowAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow_alias.async_create_flow_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateFlowAlias")
        )
        input_: capo_bedrock_agent.types.create_flow_alias_request.CreateFlowAliasRequest = {
            "name": name,
            "routing_configuration": routing_configuration,
            "flow_identifier": flow_identifier,
        }
        if description is not None:
            input_["description"] = description
        if concurrency_configuration is not None:
            input_["concurrency_configuration"] = concurrency_configuration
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

    async def get_flow_alias(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        alias_identifier: "capo_bedrock_agent.types.flow_alias_identifier.FlowAliasIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_flow_alias_response.GetFlowAliasResponse":
        """<p>Retrieves information about a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow that the alias belongs to.</p>
            alias_identifier (str): <p>The unique identifier of the alias for which to retrieve information.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_flow_alias_request.GetFlowAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_flow_alias_response.GetFlowAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow_alias.async_get_flow_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFlowAlias")
        )
        input_: capo_bedrock_agent.types.get_flow_alias_request.GetFlowAliasRequest = {
            "flow_identifier": flow_identifier,
            "alias_identifier": alias_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_flow_alias(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        alias_identifier: "capo_bedrock_agent.types.flow_alias_identifier.FlowAliasIdentifier",
        *,
        name: "capo_bedrock_agent.types.name.Name",
        routing_configuration: "capo_bedrock_agent.types.flow_alias_routing_configuration.FlowAliasRoutingConfiguration",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        concurrency_configuration: Optional[
            "capo_bedrock_agent.types.flow_alias_concurrency_configuration.FlowAliasConcurrencyConfiguration"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_flow_alias_response.UpdateFlowAliasResponse":
        """<p>Modifies the alias of a flow. Include both fields that you want to keep and ones that you want to change. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>The name of the alias.</p>
            description (str, optional): <p>A description for the alias.</p>
            routing_configuration (list[capo_bedrock_agent.types.flow_alias_routing_configuration_list_item.FlowAliasRoutingConfigurationListItem]): <p>Contains information about the version to which to map the alias.</p>
            concurrency_configuration (capo_bedrock_agent.types.flow_alias_concurrency_configuration.FlowAliasConcurrencyConfiguration, optional): <p>The configuration that specifies how nodes in the flow are executed in parallel.</p>
            flow_identifier (str): <p>The unique identifier of the flow.</p>
            alias_identifier (str): <p>The unique identifier of the alias.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_flow_alias_request.UpdateFlowAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_flow_alias_response.UpdateFlowAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_flow_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_flow_alias.async_update_flow_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateFlowAlias")
        )
        input_: capo_bedrock_agent.types.update_flow_alias_request.UpdateFlowAliasRequest = {
            "name": name,
            "routing_configuration": routing_configuration,
            "flow_identifier": flow_identifier,
            "alias_identifier": alias_identifier,
        }
        if description is not None:
            input_["description"] = description
        if concurrency_configuration is not None:
            input_["concurrency_configuration"] = concurrency_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_flow_alias(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        alias_identifier: "capo_bedrock_agent.types.flow_alias_identifier.FlowAliasIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.delete_flow_alias_response.DeleteFlowAliasResponse":
        """<p>Deletes an alias of a flow.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow that the alias belongs to.</p>
            alias_identifier (str): <p>The unique identifier of the alias to be deleted.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_flow_alias_request.DeleteFlowAliasRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_flow_alias_response.DeleteFlowAliasResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow_alias

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow_alias.async_delete_flow_alias(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFlowAlias")
        )
        input_: capo_bedrock_agent.types.delete_flow_alias_request.DeleteFlowAliasRequest = {
            "flow_identifier": flow_identifier,
            "alias_identifier": alias_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_flow_aliases(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_flow_aliases_response.ListFlowAliasesResponse":
        """<p>Returns a list of aliases for a flow.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow for which aliases are being returned.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_flow_aliases_request.ListFlowAliasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_flow_aliases_response.ListFlowAliasesResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flow_aliases

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flow_aliases.async_list_flow_aliases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFlowAliases")
        )
        input_: capo_bedrock_agent.types.list_flow_aliases_request.ListFlowAliasesRequest = {
            "flow_identifier": flow_identifier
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

    async def iter_list_flow_aliases(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.flow_alias_summary.FlowAliasSummary]":
        _token = next_token
        while True:
            _response = await self.list_flow_aliases(
                flow_identifier=flow_identifier,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("flow_alias_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_flow_version(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.flow_description.FlowDescription"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agent.types.create_flow_version_response.CreateFlowVersionResponse":
        """<p>Creates a version of the flow that you can deploy. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow that you want to create a version of.</p>
            description (str, optional): <p>A description of the version of the flow.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_flow_version_request.CreateFlowVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_flow_version_response.CreateFlowVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_flow_version.async_create_flow_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.create_flow_version_response.CreateFlowVersionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_flow_version_response

            return (
                capo_bedrock_agent.types.create_flow_version_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateFlowVersion", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.create_flow_version_request.CreateFlowVersionRequest = {
            "flow_identifier": flow_identifier
        }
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

    async def get_flow_version(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        flow_version: "capo_bedrock_agent.types.numerical_version.NumericalVersion",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        included_data: Optional[
            "capo_bedrock_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "capo_bedrock_agent.types.get_flow_version_response.GetFlowVersionResponse":
        """<p>Retrieves information about a version of a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow for which to get information.</p>
            flow_version (str): <p>The version of the flow for which to get information.</p>
            included_data (capo_bedrock_agent.types.included_data.IncludedData, optional): <p>Controls the scope of data returned. Set to <code>METADATA_ONLY</code> to return only resource metadata. Set to <code>ALL_DATA</code> or omit this field to return the full response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_flow_version_request.GetFlowVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_flow_version_response.GetFlowVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_flow_version.async_get_flow_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_flow_version_response.GetFlowVersionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_flow_version_response

            return capo_bedrock_agent.types.get_flow_version_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetFlowVersion", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_flow_version_request.GetFlowVersionRequest = {
            "flow_identifier": flow_identifier,
            "flow_version": flow_version,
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

    async def delete_flow_version(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        flow_version: "capo_bedrock_agent.types.numerical_version.NumericalVersion",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        skip_resource_in_use_check: Optional[bool] = None,
    ) -> "capo_bedrock_agent.types.delete_flow_version_response.DeleteFlowVersionResponse":
        """<p>Deletes a version of a flow.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow whose version that you want to delete</p>
            flow_version (str): <p>The version of the flow that you want to delete.</p>
            skip_resource_in_use_check (bool, optional): <p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_flow_version_request.DeleteFlowVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_flow_version_response.DeleteFlowVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_flow_version.async_delete_flow_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFlowVersion")
        )
        input_: capo_bedrock_agent.types.delete_flow_version_request.DeleteFlowVersionRequest = {
            "flow_identifier": flow_identifier,
            "flow_version": flow_version,
        }
        if skip_resource_in_use_check is not None:
            input_["skip_resource_in_use_check"] = skip_resource_in_use_check

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_flow_versions(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> (
        "capo_bedrock_agent.types.list_flow_versions_response.ListFlowVersionsResponse"
    ):
        """<p>Returns a list of information about each flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows-deploy.html">Deploy a flow in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            flow_identifier (str): <p>The unique identifier of the flow.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_flow_versions_request.ListFlowVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_flow_versions_response.ListFlowVersionsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flow_versions

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_flow_versions.async_list_flow_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFlowVersions")
        )
        input_: capo_bedrock_agent.types.list_flow_versions_request.ListFlowVersionsRequest = {
            "flow_identifier": flow_identifier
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

    async def iter_list_flow_versions(
        self,
        flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.flow_version_summary.FlowVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_flow_versions(
                flow_identifier=flow_identifier,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("flow_version_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_ingestion_job(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        ingestion_job_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_ingestion_job_response.GetIngestionJobResponse":
        """<p>Gets information about a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models (LLMs) can use your data.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the data ingestion job you want to get information on.</p>
            data_source_id (str): <p>The unique identifier of the data source for the data ingestion job you want to get information on.</p>
            ingestion_job_id (str): <p>The unique identifier of the data ingestion job you want to get information on.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_ingestion_job_request.GetIngestionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_ingestion_job_response.GetIngestionJobResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_ingestion_job

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_ingestion_job.async_get_ingestion_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetIngestionJob")
        )
        input_: capo_bedrock_agent.types.get_ingestion_job_request.GetIngestionJobRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "ingestion_job_id": ingestion_job_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_ingestion_jobs(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        filters: Optional[
            "capo_bedrock_agent.types.ingestion_job_filters.IngestionJobFilters"
        ] = None,
        sort_by: Optional[
            "capo_bedrock_agent.types.ingestion_job_sort_by.IngestionJobSortBy"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_ingestion_jobs_response.ListIngestionJobsResponse":
        """<p>Lists the data ingestion jobs for a data source. The list also includes information about each job.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the list of data ingestion jobs.</p>
            data_source_id (str): <p>The unique identifier of the data source for the list of data ingestion jobs.</p>
            filters (list[capo_bedrock_agent.types.ingestion_job_filter.IngestionJobFilter], optional): <p>Contains information about the filters for filtering the data.</p>
            sort_by (capo_bedrock_agent.types.ingestion_job_sort_by.IngestionJobSortBy, optional): <p>Contains details about how to sort the data.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_ingestion_jobs_request.ListIngestionJobsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_ingestion_jobs_response.ListIngestionJobsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_ingestion_jobs

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_ingestion_jobs.async_list_ingestion_jobs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListIngestionJobs")
        )
        input_: capo_bedrock_agent.types.list_ingestion_jobs_request.ListIngestionJobsRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
        }
        if filters is not None:
            input_["filters"] = filters
        if sort_by is not None:
            input_["sort_by"] = sort_by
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

    async def iter_list_ingestion_jobs(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        filters: Optional[
            "capo_bedrock_agent.types.ingestion_job_filters.IngestionJobFilters"
        ] = None,
        sort_by: Optional[
            "capo_bedrock_agent.types.ingestion_job_sort_by.IngestionJobSortBy"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.ingestion_job_summary.IngestionJobSummary]":
        _token = next_token
        while True:
            _response = await self.list_ingestion_jobs(
                knowledge_base_id=knowledge_base_id,
                data_source_id=data_source_id,
                config_overrides=config_overrides,
                filters=filters,
                sort_by=sort_by,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("ingestion_job_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_ingestion_job(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
    ) -> "capo_bedrock_agent.types.start_ingestion_job_response.StartIngestionJobResponse":
        """<p>Begins a data ingestion job. Data sources are ingested into your knowledge base so that Large Language Models (LLMs) can use your data.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the data ingestion job.</p>
            data_source_id (str): <p>The unique identifier of the data source you want to ingest into your knowledge base.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            description (str, optional): <p>A description of the data ingestion job.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.start_ingestion_job_request.StartIngestionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.start_ingestion_job_response.StartIngestionJobResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.start_ingestion_job

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.start_ingestion_job.async_start_ingestion_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartIngestionJob")
        )
        input_: capo_bedrock_agent.types.start_ingestion_job_request.StartIngestionJobRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_ingestion_job(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        ingestion_job_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> (
        "capo_bedrock_agent.types.stop_ingestion_job_response.StopIngestionJobResponse"
    ):
        """<p>Stops a currently running data ingestion job. You can send a <code>StartIngestionJob</code> request again to ingest the rest of your data when you are ready.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base for the data ingestion job you want to stop.</p>
            data_source_id (str): <p>The unique identifier of the data source for the data ingestion job you want to stop.</p>
            ingestion_job_id (str): <p>The unique identifier of the data ingestion job you want to stop.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.stop_ingestion_job_request.StopIngestionJobRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.stop_ingestion_job_response.StopIngestionJobResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.stop_ingestion_job

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.stop_ingestion_job.async_stop_ingestion_job(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StopIngestionJob")
        )
        input_: capo_bedrock_agent.types.stop_ingestion_job_request.StopIngestionJobRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "ingestion_job_id": ingestion_job_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_knowledge_base_documents(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        document_identifiers: "capo_bedrock_agent.types.document_identifiers.DocumentIdentifiers",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agent.types.delete_knowledge_base_documents_response.DeleteKnowledgeBaseDocumentsResponse":
        """<p>Deletes documents from a data source and syncs the changes to the knowledge base that is connected to it. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html">Ingest changes directly into a knowledge base</a> in the Amazon Bedrock User Guide.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that is connected to the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source that contains the documents.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            document_identifiers (list[capo_bedrock_agent.types.document_identifier.DocumentIdentifier]): <p>A list of objects, each of which contains information to identify a document to delete.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_knowledge_base_documents_request.DeleteKnowledgeBaseDocumentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_knowledge_base_documents_response.DeleteKnowledgeBaseDocumentsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_knowledge_base_documents

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_knowledge_base_documents.async_delete_knowledge_base_documents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteKnowledgeBaseDocuments")
        )
        input_: capo_bedrock_agent.types.delete_knowledge_base_documents_request.DeleteKnowledgeBaseDocumentsRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "document_identifiers": document_identifiers,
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

    async def get_knowledge_base_documents(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        document_identifiers: "capo_bedrock_agent.types.document_identifiers.DocumentIdentifiers",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_knowledge_base_documents_response.GetKnowledgeBaseDocumentsResponse":
        """<p>Retrieves specific documents from a data source that is connected to a knowledge base. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html">Ingest changes directly into a knowledge base</a> in the Amazon Bedrock User Guide.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that is connected to the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source that contains the documents.</p>
            document_identifiers (list[capo_bedrock_agent.types.document_identifier.DocumentIdentifier]): <p>A list of objects, each of which contains information to identify a document for which to retrieve information.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_knowledge_base_documents_request.GetKnowledgeBaseDocumentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_knowledge_base_documents_response.GetKnowledgeBaseDocumentsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_knowledge_base_documents

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_knowledge_base_documents.async_get_knowledge_base_documents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetKnowledgeBaseDocuments")
        )
        input_: capo_bedrock_agent.types.get_knowledge_base_documents_request.GetKnowledgeBaseDocumentsRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "document_identifiers": document_identifiers,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def ingest_knowledge_base_documents(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        documents: "capo_bedrock_agent.types.knowledge_base_documents.KnowledgeBaseDocuments",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agent.types.ingest_knowledge_base_documents_response.IngestKnowledgeBaseDocumentsResponse":
        """<p>Ingests documents directly into the knowledge base that is connected to the data source. The <code>dataSourceType</code> specified in the content for each document must match the type of the data source that you specify in the header. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html">Ingest changes directly into a knowledge base</a> in the Amazon Bedrock User Guide.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to ingest the documents into.</p>
            data_source_id (str): <p>The unique identifier of the data source connected to the knowledge base that you're adding documents to.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            documents (list[capo_bedrock_agent.types.knowledge_base_document.KnowledgeBaseDocument]): <p>A list of objects, each of which contains information about the documents to add.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.ingest_knowledge_base_documents_request.IngestKnowledgeBaseDocumentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.ingest_knowledge_base_documents_response.IngestKnowledgeBaseDocumentsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.ingest_knowledge_base_documents

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.ingest_knowledge_base_documents.async_ingest_knowledge_base_documents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.ingest_knowledge_base_documents_request.IngestKnowledgeBaseDocumentsRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.ingest_knowledge_base_documents_request

            return capo_bedrock_agent.types.ingest_knowledge_base_documents_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "IngestKnowledgeBaseDocuments", redact_input=_redact_input
            ),
        )
        input_: capo_bedrock_agent.types.ingest_knowledge_base_documents_request.IngestKnowledgeBaseDocumentsRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
            "documents": documents,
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

    async def list_knowledge_base_documents(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_knowledge_base_documents_response.ListKnowledgeBaseDocumentsResponse":
        """<p>Retrieves all the documents contained in a data source that is connected to a knowledge base. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-direct-ingestion.html">Ingest changes directly into a knowledge base</a> in the Amazon Bedrock User Guide.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that is connected to the data source.</p>
            data_source_id (str): <p>The unique identifier of the data source that contains the documents.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_knowledge_base_documents_request.ListKnowledgeBaseDocumentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_knowledge_base_documents_response.ListKnowledgeBaseDocumentsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_knowledge_base_documents

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_knowledge_base_documents.async_list_knowledge_base_documents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListKnowledgeBaseDocuments")
        )
        input_: capo_bedrock_agent.types.list_knowledge_base_documents_request.ListKnowledgeBaseDocumentsRequest = {
            "knowledge_base_id": knowledge_base_id,
            "data_source_id": data_source_id,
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

    async def iter_list_knowledge_base_documents(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        data_source_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.knowledge_base_document_detail.KnowledgeBaseDocumentDetail]":
        _token = next_token
        while True:
            _response = await self.list_knowledge_base_documents(
                knowledge_base_id=knowledge_base_id,
                data_source_id=data_source_id,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("document_details",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def associate_agent_knowledge_base(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        description: "capo_bedrock_agent.types.description.Description",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        knowledge_base_state: Optional[
            "capo_bedrock_agent.types.knowledge_base_state.KnowledgeBaseState"
        ] = None,
    ) -> "capo_bedrock_agent.types.associate_agent_knowledge_base_response.AssociateAgentKnowledgeBaseResponse":
        """<p>Associates a knowledge base with an agent. If a knowledge base is associated and its <code>indexState</code> is set to <code>Enabled</code>, the agent queries the knowledge base for information to augment its response to the user.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent with which you want to associate the knowledge base.</p>
            agent_version (str): <p>The version of the agent with which you want to associate the knowledge base.</p>
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to associate with the agent.</p>
            description (str): <p>A description of what the agent should use the knowledge base for.</p>
            knowledge_base_state (capo_bedrock_agent.types.knowledge_base_state.KnowledgeBaseState, optional): <p>Specifies whether to use the knowledge base or not when sending an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html">InvokeAgent</a> request.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.associate_agent_knowledge_base_request.AssociateAgentKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.associate_agent_knowledge_base_response.AssociateAgentKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.associate_agent_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.associate_agent_knowledge_base.async_associate_agent_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateAgentKnowledgeBase")
        )
        input_: capo_bedrock_agent.types.associate_agent_knowledge_base_request.AssociateAgentKnowledgeBaseRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "knowledge_base_id": knowledge_base_id,
            "description": description,
        }
        if knowledge_base_state is not None:
            input_["knowledge_base_state"] = knowledge_base_state

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_knowledge_base(
        self,
        name: "capo_bedrock_agent.types.name.Name",
        *,
        role_arn: "capo_bedrock_agent.types.knowledge_base_role_arn.KnowledgeBaseRoleArn",
        knowledge_base_configuration: "capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        storage_configuration: Optional[
            "capo_bedrock_agent.types.storage_configuration.StorageConfiguration"
        ] = None,
        user_context_mode_for_retrieval: Optional[
            "capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval"
        ] = None,
        trusted_identity_sources: Optional[
            "capo_bedrock_agent.types.trusted_identity_sources.TrustedIdentitySources"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_knowledge_base_response.CreateKnowledgeBaseResponse":
        """<p>Creates a knowledge base. A knowledge base contains your data sources so that Large Language Models (LLMs) can use your data. To create a knowledge base, you must first set up your data sources and configure a supported vector store. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowlege-base-prereq.html">Set up a knowledge base</a>.</p> <note> <p>To create a managed knowledge base, provide a <code>managedKnowledgeBaseConfiguration</code> during creation. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html">Build a managed knowledge base</a>.</p> </note> <ul> <li> <p>Provide the <code>name</code> and an optional <code>description</code>.</p> </li> <li> <p>Provide the Amazon Resource Name (ARN) with permissions to create a knowledge base in the <code>roleArn</code> field.</p> </li> <li> <p>For managed knowledge bases, set <code>embeddingModelType</code> to <code>MANAGED</code> to use the service-managed embedding model, or <code>CUSTOM</code> with an <code>embeddingModelArn</code> to use your own. To use your own KMS key for encryption, provide the ARN in <code>serverSideEncryptionConfiguration</code>. No vector store configuration is required for managed knowledge bases.</p> </li> <li> <p>For self-managed knowledge bases, provide the embedding model to use in the <code>embeddingModelArn</code> field in the <code>knowledgeBaseConfiguration</code> object.</p> </li> <li> <p>For self-managed knowledge bases, provide the configuration for your vector store in the <code>storageConfiguration</code> object.</p> <ul> <li> <p>For an Amazon OpenSearch Service database, use the <code>opensearchServerlessConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-oss.html">Create a vector store in Amazon OpenSearch Service</a>.</p> </li> <li> <p>For an Amazon Aurora database, use the <code>RdsConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-rds.html">Create a vector store in Amazon Aurora</a>.</p> </li> <li> <p>For a Pinecone database, use the <code>pineconeConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-pinecone.html">Create a vector store in Pinecone</a>.</p> </li> <li> <p>For a Redis Enterprise Cloud database, use the <code>redisEnterpriseCloudConfiguration</code> object. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup-redis.html">Create a vector store in Redis Enterprise Cloud</a>.</p> </li> </ul> </li> </ul>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            name (str): <p>A name for the knowledge base.</p>
            description (str, optional): <p>A description of the knowledge base.</p>
            role_arn (str): <p>The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base.</p>
            knowledge_base_configuration (capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration): <p>Contains details about the embeddings model used for the knowledge base.</p>
            storage_configuration (capo_bedrock_agent.types.storage_configuration.StorageConfiguration, optional): <p>Contains details about the configuration of the vector database used for the knowledge base.</p>
            user_context_mode_for_retrieval (capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval, optional): <p>Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base uses <code>API_INPUT_ONLY</code>.</p>
            trusted_identity_sources (list[capo_bedrock_agent.types.trusted_identity_source.TrustedIdentitySource], optional): <p>Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.</p> <p>By default, the knowledge base trusts sessions from an identity store or identity provider in your account. Use this list to also trust identity sources in other accounts. The list applies only when <code>userContextModeForRetrieval</code> isn't <code>API_INPUT_ONLY</code>.</p>
            tags (dict[str, str], optional): <p>Specify the key-value pairs for the tags that you want to attach to your knowledge base in this object.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_knowledge_base_request.CreateKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_knowledge_base_response.CreateKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_knowledge_base.async_create_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_knowledge_base_request.CreateKnowledgeBaseRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_knowledge_base_request

            return capo_bedrock_agent.types.create_knowledge_base_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_knowledge_base_response.CreateKnowledgeBaseResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_knowledge_base_response

            return capo_bedrock_agent.types.create_knowledge_base_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateKnowledgeBase",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.create_knowledge_base_request.CreateKnowledgeBaseRequest = {
            "name": name,
            "role_arn": role_arn,
            "knowledge_base_configuration": knowledge_base_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration
        if user_context_mode_for_retrieval is not None:
            input_["user_context_mode_for_retrieval"] = user_context_mode_for_retrieval
        if trusted_identity_sources is not None:
            input_["trusted_identity_sources"] = trusted_identity_sources
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_knowledge_base(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.delete_knowledge_base_response.DeleteKnowledgeBaseResponse":
        """<p>Deletes a knowledge base. Before deleting a knowledge base, you should disassociate the knowledge base from any agents that it is associated with by making a <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_DisassociateAgentKnowledgeBase.html">DisassociateAgentKnowledgeBase</a> request.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to delete.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_knowledge_base_request.DeleteKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_knowledge_base_response.DeleteKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_knowledge_base.async_delete_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteKnowledgeBase")
        )
        input_: capo_bedrock_agent.types.delete_knowledge_base_request.DeleteKnowledgeBaseRequest = {
            "knowledge_base_id": knowledge_base_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_agent_knowledge_base(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.disassociate_agent_knowledge_base_response.DisassociateAgentKnowledgeBaseResponse":
        """<p>Disassociates a knowledge base from an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent from which to disassociate the knowledge base.</p>
            agent_version (str): <p>The version of the agent from which to disassociate the knowledge base.</p>
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to disassociate.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.disassociate_agent_knowledge_base_request.DisassociateAgentKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.disassociate_agent_knowledge_base_response.DisassociateAgentKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.disassociate_agent_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.disassociate_agent_knowledge_base.async_disassociate_agent_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateAgentKnowledgeBase")
        )
        input_: capo_bedrock_agent.types.disassociate_agent_knowledge_base_request.DisassociateAgentKnowledgeBaseRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "knowledge_base_id": knowledge_base_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_knowledge_base(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_knowledge_base_response.GetAgentKnowledgeBaseResponse":
        """<p>Gets information about a knowledge base associated with an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent with which the knowledge base is associated.</p>
            agent_version (str): <p>The version of the agent with which the knowledge base is associated.</p>
            knowledge_base_id (str): <p>The unique identifier of the knowledge base associated with the agent.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_knowledge_base_request.GetAgentKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_knowledge_base_response.GetAgentKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_knowledge_base.async_get_agent_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgentKnowledgeBase")
        )
        input_: capo_bedrock_agent.types.get_agent_knowledge_base_request.GetAgentKnowledgeBaseRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "knowledge_base_id": knowledge_base_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_knowledge_base(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> (
        "capo_bedrock_agent.types.get_knowledge_base_response.GetKnowledgeBaseResponse"
    ):
        """<p>Gets information about a knowledge base.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base you want to get information on.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_knowledge_base_request.GetKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_knowledge_base_response.GetKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_knowledge_base.async_get_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_knowledge_base_response.GetKnowledgeBaseResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_knowledge_base_response

            return (
                capo_bedrock_agent.types.get_knowledge_base_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetKnowledgeBase", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_knowledge_base_request.GetKnowledgeBaseRequest = {
            "knowledge_base_id": knowledge_base_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_knowledge_bases(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_agent_knowledge_bases_response.ListAgentKnowledgeBasesResponse":
        """<p>Lists knowledge bases associated with an agent and information about each one.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent for which to return information about knowledge bases associated with it.</p>
            agent_version (str): <p>The version of the agent for which to return information about knowledge bases associated with it.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agent_knowledge_bases_request.ListAgentKnowledgeBasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agent_knowledge_bases_response.ListAgentKnowledgeBasesResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_knowledge_bases

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_knowledge_bases.async_list_agent_knowledge_bases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentKnowledgeBases")
        )
        input_: capo_bedrock_agent.types.list_agent_knowledge_bases_request.ListAgentKnowledgeBasesRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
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

    async def iter_list_agent_knowledge_bases(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.version.Version",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.agent_knowledge_base_summary.AgentKnowledgeBaseSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_knowledge_bases(
                agent_id=agent_id,
                agent_version=agent_version,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agent_knowledge_base_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_knowledge_bases(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_knowledge_bases_response.ListKnowledgeBasesResponse":
        """<p>Lists the knowledge bases in an account. The list also includesinformation about each knowledge base.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_knowledge_bases_request.ListKnowledgeBasesRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_knowledge_bases_response.ListKnowledgeBasesResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_knowledge_bases

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_knowledge_bases.async_list_knowledge_bases(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListKnowledgeBases")
        )
        input_: capo_bedrock_agent.types.list_knowledge_bases_request.ListKnowledgeBasesRequest = {}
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

    async def iter_list_knowledge_bases(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.knowledge_base_summary.KnowledgeBaseSummary]":
        _token = next_token
        while True:
            _response = await self.list_knowledge_bases(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("knowledge_base_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def update_agent_knowledge_base(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.draft_version.DraftVersion",
        *,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        knowledge_base_state: Optional[
            "capo_bedrock_agent.types.knowledge_base_state.KnowledgeBaseState"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_agent_knowledge_base_response.UpdateAgentKnowledgeBaseResponse":
        """<p>Updates the configuration for a knowledge base that has been associated with an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent associated with the knowledge base that you want to update.</p>
            agent_version (str): <p>The version of the agent associated with the knowledge base that you want to update.</p>
            knowledge_base_id (str): <p>The unique identifier of the knowledge base that has been associated with an agent.</p>
            description (str, optional): <p>Specifies a new description for the knowledge base associated with an agent.</p>
            knowledge_base_state (capo_bedrock_agent.types.knowledge_base_state.KnowledgeBaseState, optional): <p>Specifies whether the agent uses the knowledge base or not when sending an <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent-runtime_InvokeAgent.html">InvokeAgent</a> request.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_agent_knowledge_base_request.UpdateAgentKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_agent_knowledge_base_response.UpdateAgentKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_agent_knowledge_base.async_update_agent_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAgentKnowledgeBase")
        )
        input_: capo_bedrock_agent.types.update_agent_knowledge_base_request.UpdateAgentKnowledgeBaseRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
            "knowledge_base_id": knowledge_base_id,
        }
        if description is not None:
            input_["description"] = description
        if knowledge_base_state is not None:
            input_["knowledge_base_state"] = knowledge_base_state

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_knowledge_base(
        self,
        knowledge_base_id: "capo_bedrock_agent.types.id.Id",
        *,
        name: "capo_bedrock_agent.types.name.Name",
        role_arn: "capo_bedrock_agent.types.knowledge_base_role_arn.KnowledgeBaseRoleArn",
        knowledge_base_configuration: "capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.description.Description"
        ] = None,
        storage_configuration: Optional[
            "capo_bedrock_agent.types.storage_configuration.StorageConfiguration"
        ] = None,
        metadata_configurations: Optional[
            "capo_bedrock_agent.types.metadata_configurations.MetadataConfigurations"
        ] = None,
        user_context_mode_for_retrieval: Optional[
            "capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval"
        ] = None,
        trusted_identity_sources: Optional[
            "capo_bedrock_agent.types.trusted_identity_sources.TrustedIdentitySources"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_knowledge_base_response.UpdateKnowledgeBaseResponse":
        """<p>Updates the configuration of a knowledge base with the fields that you specify. Because all fields will be overwritten, you must include the same values for fields that you want to keep the same.</p> <p>You can change the following fields:</p> <ul> <li> <p> <code>name</code> </p> </li> <li> <p> <code>description</code> </p> </li> <li> <p> <code>roleArn</code> </p> </li> </ul> <p>You can't change the <code>knowledgeBaseConfiguration</code> or <code>storageConfiguration</code> fields, so you must specify the same configurations as when you created the knowledge base. You can send a <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_GetKnowledgeBase.html">GetKnowledgeBase</a> request and copy the same configurations.</p>

        Args:
            knowledge_base_id (str): <p>The unique identifier of the knowledge base to update.</p>
            name (str): <p>Specifies a new name for the knowledge base.</p>
            description (str, optional): <p>Specifies a new description for the knowledge base.</p>
            role_arn (str): <p>Specifies a different Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge base.</p>
            knowledge_base_configuration (capo_bedrock_agent.types.knowledge_base_configuration.KnowledgeBaseConfiguration): <p>Specifies the configuration for the embeddings model used for the knowledge base. You must use the same configuration as when the knowledge base was created.</p>
            storage_configuration (capo_bedrock_agent.types.storage_configuration.StorageConfiguration, optional): <p>Specifies the configuration for the vector store used for the knowledge base. You must use the same configuration as when the knowledge base was created.</p>
            metadata_configurations (list[capo_bedrock_agent.types.metadata_configuration.MetadataConfiguration], optional): <p>Specifies up to 30 custom metadata field configurations for a managed knowledge base.</p> <p>The list that you specify replaces the existing configurations. The update removes any configuration that you leave out, and its field is no longer searchable. An empty list removes all configurations. If you don't specify a list, the existing configurations don't change.</p>
            user_context_mode_for_retrieval (capo_bedrock_agent.types.user_context_mode_for_retrieval.UserContextModeForRetrieval, optional): <p>Specifies the end-user identity that you want the knowledge base to use to filter retrieval results by document access controls. If you don't specify a value, the knowledge base keeps its current value.</p>
            trusted_identity_sources (list[capo_bedrock_agent.types.trusted_identity_source.TrustedIdentitySource], optional): <p>Specifies up to 5 identity sources that you want the knowledge base to trust for identity-enhanced sessions. An identity source is an AWS IAM Identity Center identity store or an AWS Identity and Access Management (IAM) identity provider.</p> <p>The list that you specify replaces the existing list. To remove all identity sources, specify an empty list. If you don't specify a list, the knowledge base keeps its current identity sources.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_knowledge_base_request.UpdateKnowledgeBaseRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_knowledge_base_response.UpdateKnowledgeBaseResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_knowledge_base

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_knowledge_base.async_update_knowledge_base(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_knowledge_base_request.UpdateKnowledgeBaseRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_knowledge_base_request

            return capo_bedrock_agent.types.update_knowledge_base_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_knowledge_base_response.UpdateKnowledgeBaseResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_knowledge_base_response

            return capo_bedrock_agent.types.update_knowledge_base_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateKnowledgeBase",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.update_knowledge_base_request.UpdateKnowledgeBaseRequest = {
            "knowledge_base_id": knowledge_base_id,
            "name": name,
            "role_arn": role_arn,
            "knowledge_base_configuration": knowledge_base_configuration,
        }
        if description is not None:
            input_["description"] = description
        if storage_configuration is not None:
            input_["storage_configuration"] = storage_configuration
        if metadata_configurations is not None:
            input_["metadata_configurations"] = metadata_configurations
        if user_context_mode_for_retrieval is not None:
            input_["user_context_mode_for_retrieval"] = user_context_mode_for_retrieval
        if trusted_identity_sources is not None:
            input_["trusted_identity_sources"] = trusted_identity_sources

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_prompt(
        self,
        name: "capo_bedrock_agent.types.prompt_name.PromptName",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.prompt_description.PromptDescription"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        default_variant: Optional[
            "capo_bedrock_agent.types.prompt_variant_name.PromptVariantName"
        ] = None,
        variants: Optional[
            "capo_bedrock_agent.types.prompt_variant_list.PromptVariantList"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_prompt_response.CreatePromptResponse":
        """<p>Creates a prompt in your prompt library that you can add to a flow. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html">Prompt management in Amazon Bedrock</a>, <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-create.html">Create a prompt using Prompt management</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/flows.html">Prompt flows in Amazon Bedrock</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>A name for the prompt.</p>
            description (str, optional): <p>A description for the prompt.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt.</p>
            default_variant (str, optional): <p>The name of the default variant for the prompt. This value must match the <code>name</code> field in the relevant <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html">PromptVariant</a> object.</p>
            variants (list[capo_bedrock_agent.types.prompt_variant.PromptVariant], optional): <p>A list of objects, each containing details about a variant of the prompt.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the prompt. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html">Tagging resources in Amazon Bedrock</a>.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_prompt_request.CreatePromptRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_prompt_response.CreatePromptResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_prompt

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_prompt.async_create_prompt(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_prompt_request.CreatePromptRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_prompt_request

            return capo_bedrock_agent.types.create_prompt_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_prompt_response.CreatePromptResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_prompt_response

            return capo_bedrock_agent.types.create_prompt_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreatePrompt", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.create_prompt_request.CreatePromptRequest = {
            "name": name
        }
        if description is not None:
            input_["description"] = description
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if default_variant is not None:
            input_["default_variant"] = default_variant
        if variants is not None:
            input_["variants"] = variants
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

    async def get_prompt(
        self,
        prompt_identifier: "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        prompt_version: Optional["capo_bedrock_agent.types.version.Version"] = None,
        included_data: Optional[
            "capo_bedrock_agent.types.included_data.IncludedData"
        ] = None,
    ) -> "capo_bedrock_agent.types.get_prompt_response.GetPromptResponse":
        """<p>Retrieves information about the working draft (<code>DRAFT</code> version) of a prompt or a version of it, depending on whether you include the <code>promptVersion</code> field or not. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-view.html">View information about prompts using Prompt management</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html#prompt-management-versions-view.html">View information about a version of your prompt</a> in the Amazon Bedrock User Guide.</p>

        Args:
            prompt_identifier (str): <p>The unique identifier of the prompt.</p>
            prompt_version (str, optional): <p>The version of the prompt about which you want to retrieve information. Omit this field to return information about the working draft of the prompt.</p>
            included_data (capo_bedrock_agent.types.included_data.IncludedData, optional): <p>Controls the scope of data returned. Set to <code>METADATA_ONLY</code> to return only resource metadata. Set to <code>ALL_DATA</code> or omit this field to return the full response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_prompt_request.GetPromptRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_prompt_response.GetPromptResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_prompt

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_prompt.async_get_prompt(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_prompt_response.GetPromptResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_prompt_response

            return capo_bedrock_agent.types.get_prompt_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPrompt", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_prompt_request.GetPromptRequest = {
            "prompt_identifier": prompt_identifier
        }
        if prompt_version is not None:
            input_["prompt_version"] = prompt_version
        if included_data is not None:
            input_["included_data"] = included_data

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_prompt(
        self,
        prompt_identifier: "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier",
        *,
        name: "capo_bedrock_agent.types.prompt_name.PromptName",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.prompt_description.PromptDescription"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        default_variant: Optional[
            "capo_bedrock_agent.types.prompt_variant_name.PromptVariantName"
        ] = None,
        variants: Optional[
            "capo_bedrock_agent.types.prompt_variant_list.PromptVariantList"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_prompt_response.UpdatePromptResponse":
        """<p>Modifies a prompt in your prompt library. Include both fields that you want to keep and fields that you want to replace. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html">Prompt management in Amazon Bedrock</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-edit">Edit prompts in your prompt library</a> in the Amazon Bedrock User Guide.</p>

        Args:
            name (str): <p>A name for the prompt.</p>
            description (str, optional): <p>A description for the prompt.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of the KMS key to encrypt the prompt.</p>
            default_variant (str, optional): <p>The name of the default variant for the prompt. This value must match the <code>name</code> field in the relevant <a href="https://docs.aws.amazon.com/bedrock/latest/APIReference/API_agent_PromptVariant.html">PromptVariant</a> object.</p>
            variants (list[capo_bedrock_agent.types.prompt_variant.PromptVariant], optional): <p>A list of objects, each containing details about a variant of the prompt.</p>
            prompt_identifier (str): <p>The unique identifier of the prompt.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_prompt_request.UpdatePromptRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_prompt_response.UpdatePromptResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_prompt

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_prompt.async_update_prompt(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_prompt_request.UpdatePromptRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_prompt_request

            return capo_bedrock_agent.types.update_prompt_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_prompt_response.UpdatePromptResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_prompt_response

            return capo_bedrock_agent.types.update_prompt_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdatePrompt", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_bedrock_agent.types.update_prompt_request.UpdatePromptRequest = {
            "name": name,
            "prompt_identifier": prompt_identifier,
        }
        if description is not None:
            input_["description"] = description
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if default_variant is not None:
            input_["default_variant"] = default_variant
        if variants is not None:
            input_["variants"] = variants

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_prompt(
        self,
        prompt_identifier: "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        prompt_version: Optional[
            "capo_bedrock_agent.types.numerical_version.NumericalVersion"
        ] = None,
    ) -> "capo_bedrock_agent.types.delete_prompt_response.DeletePromptResponse":
        """<p>Deletes a prompt or a version of it, depending on whether you include the <code>promptVersion</code> field or not. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-delete.html">Delete prompts from the Prompt management tool</a> and <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html#prompt-management-versions-delete.html">Delete a version of a prompt from the Prompt management tool</a> in the Amazon Bedrock User Guide.</p>

        Args:
            prompt_identifier (str): <p>The unique identifier of the prompt.</p>
            prompt_version (str, optional): <p>The version of the prompt to delete. To delete the prompt, omit this field.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_prompt_request.DeletePromptRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_prompt_response.DeletePromptResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_prompt

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_prompt.async_delete_prompt(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePrompt")
        )
        input_: capo_bedrock_agent.types.delete_prompt_request.DeletePromptRequest = {
            "prompt_identifier": prompt_identifier
        }
        if prompt_version is not None:
            input_["prompt_version"] = prompt_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_prompts(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        prompt_identifier: Optional[
            "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_prompts_response.ListPromptsResponse":
        """<p>Returns either information about the working draft (<code>DRAFT</code> version) of each prompt in an account, or information about of all versions of a prompt, depending on whether you include the <code>promptIdentifier</code> field or not. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-manage.html#prompt-management-view.html">View information about prompts using Prompt management</a> in the Amazon Bedrock User Guide.</p>

        Args:
            prompt_identifier (str, optional): <p>The unique identifier of the prompt for whose versions you want to return information. Omit this field to list information about all prompts in an account.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_prompts_request.ListPromptsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_prompts_response.ListPromptsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_prompts

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_prompts.async_list_prompts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPrompts")
        )
        input_: capo_bedrock_agent.types.list_prompts_request.ListPromptsRequest = {}
        if prompt_identifier is not None:
            input_["prompt_identifier"] = prompt_identifier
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

    async def iter_list_prompts(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        prompt_identifier: Optional[
            "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier"
        ] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.prompt_summary.PromptSummary]":
        _token = next_token
        while True:
            _response = await self.list_prompts(
                config_overrides=config_overrides,
                prompt_identifier=prompt_identifier,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("prompt_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_prompt_version(
        self,
        prompt_identifier: "capo_bedrock_agent.types.prompt_identifier.PromptIdentifier",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.prompt_description.PromptDescription"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_prompt_version_response.CreatePromptVersionResponse":
        """<p>Creates a static snapshot of your prompt that can be deployed to production. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-deploy.html">Deploy prompts using Prompt management by creating versions</a> in the Amazon Bedrock User Guide.</p>

        Args:
            prompt_identifier (str): <p>The unique identifier of the prompt that you want to create a version of.</p>
            description (str, optional): <p>A description for the version of the prompt.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token matches a previous request, Amazon Bedrock ignores the request, but does not return an error. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a>.</p>
            tags (dict[str, str], optional): <p>Any tags that you want to attach to the version of the prompt. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/tagging.html">Tagging resources in Amazon Bedrock</a>.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_prompt_version_request.CreatePromptVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_prompt_version_response.CreatePromptVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_prompt_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_prompt_version.async_create_prompt_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.create_prompt_version_response.CreatePromptVersionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_prompt_version_response

            return capo_bedrock_agent.types.create_prompt_version_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreatePromptVersion", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.create_prompt_version_request.CreatePromptVersionRequest = {
            "prompt_identifier": prompt_identifier
        }
        if description is not None:
            input_["description"] = description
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

    async def create_retrieval_instruction(
        self,
        name: "capo_bedrock_agent.types.retrieval_instruction_name.RetrievalInstructionName",
        *,
        instruction: "capo_bedrock_agent.types.retrieval_instruction_content.RetrievalInstructionContent",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
        description: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_description.RetrievalInstructionDescription"
        ] = None,
        customer_encryption_key_arn: Optional[
            "capo_bedrock_agent.types.kms_key_arn.KmsKeyArn"
        ] = None,
        tags: Optional["capo_bedrock_agent.types.tags_map.TagsMap"] = None,
    ) -> "capo_bedrock_agent.types.create_retrieval_instruction_response.CreateRetrievalInstructionResponse":
        """<p>Creates a new retrieval instruction. The retrieval instruction is usable once its status becomes ACTIVE. Use GetRetrievalInstruction to check whether it is ready.</p>

        Args:
            client_token (str, optional): <p>A caller-supplied token that makes a retried create return the existing resource rather than a second one. The window is 8 hours.</p>
            name (str): <p>Specifies the name of the retrieval instruction.</p>
            instruction (capo_bedrock_agent.types.retrieval_instruction_content.RetrievalInstructionContent): <p>The instruction content, as a set of named fields. Get does not return this field until the create review passes.</p>
            description (str, optional): <p>Specifies a description of the retrieval instruction.</p>
            customer_encryption_key_arn (str, optional): <p>The Amazon Resource Name (ARN) of a customer managed AWS Key Management Service (AWS KMS) key used to encrypt the instruction content at rest. If you omit it, the service uses an AWS owned key. You fix the key at create and cannot change it later.</p>
            tags (dict[str, str], optional): <p>Tags for the retrieval instruction.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_retrieval_instruction_request.CreateRetrievalInstructionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_retrieval_instruction_response.CreateRetrievalInstructionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_retrieval_instruction

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_retrieval_instruction.async_create_retrieval_instruction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_retrieval_instruction_request.CreateRetrievalInstructionRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_retrieval_instruction_request

            return capo_bedrock_agent.types.create_retrieval_instruction_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_retrieval_instruction_response.CreateRetrievalInstructionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_retrieval_instruction_response

            return capo_bedrock_agent.types.create_retrieval_instruction_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateRetrievalInstruction",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.create_retrieval_instruction_request.CreateRetrievalInstructionRequest = {
            "name": name,
            "instruction": instruction,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if customer_encryption_key_arn is not None:
            input_["customer_encryption_key_arn"] = customer_encryption_key_arn
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_retrieval_instruction(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        retrieval_instruction_version: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_version_selector.RetrievalInstructionVersionSelector"
        ] = None,
    ) -> "capo_bedrock_agent.types.get_retrieval_instruction_response.GetRetrievalInstructionResponse":
        """<p>Gets a retrieval instruction. Also used to poll the terminal reporting of an asynchronous create or update.</p>

        Args:
            retrieval_instruction_id (str): <p>The identifier of the retrieval instruction to get.</p>
            retrieval_instruction_version (str, optional): <p>The version to return: a version number, or DRAFT for the retrieval instruction's current reviewed content. When omitted, DRAFT is used. This default is permanent: omitting retrievalInstructionVersion will never resolve to a numbered version.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_retrieval_instruction_request.GetRetrievalInstructionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_retrieval_instruction_response.GetRetrievalInstructionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_retrieval_instruction

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_retrieval_instruction.async_get_retrieval_instruction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_retrieval_instruction_response.GetRetrievalInstructionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_retrieval_instruction_response

            return capo_bedrock_agent.types.get_retrieval_instruction_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetRetrievalInstruction", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_retrieval_instruction_request.GetRetrievalInstructionRequest = {
            "retrieval_instruction_id": retrieval_instruction_id
        }
        if retrieval_instruction_version is not None:
            input_["retrieval_instruction_version"] = retrieval_instruction_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_retrieval_instruction(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        instruction: "capo_bedrock_agent.types.retrieval_instruction_content.RetrievalInstructionContent",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_description.RetrievalInstructionDescription"
        ] = None,
    ) -> "capo_bedrock_agent.types.update_retrieval_instruction_response.UpdateRetrievalInstructionResponse":
        """<p>Updates the content of a retrieval instruction. The update is processed asynchronously; the stored content is a candidate until content review passes, and the served content does not change while the update is in flight. The service rejects the request with ConflictException while lastTransitionStatus is CREATING or UPDATING.</p>

        Args:
            retrieval_instruction_id (str): <p>The identifier of the retrieval instruction to update.</p>
            instruction (capo_bedrock_agent.types.retrieval_instruction_content.RetrievalInstructionContent): <p>The replacement instruction content. This is a full replacement of all four fields, not a patch. During UPDATING, Get continues to return the previously-served content until the update review passes.</p>
            description (str, optional): <p>A replacement description; applied together with the content when the review passes. Omit to clear.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.update_retrieval_instruction_request.UpdateRetrievalInstructionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.update_retrieval_instruction_response.UpdateRetrievalInstructionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_retrieval_instruction

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.update_retrieval_instruction.async_update_retrieval_instruction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.update_retrieval_instruction_request.UpdateRetrievalInstructionRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_retrieval_instruction_request

            return capo_bedrock_agent.types.update_retrieval_instruction_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.update_retrieval_instruction_response.UpdateRetrievalInstructionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.update_retrieval_instruction_response

            return capo_bedrock_agent.types.update_retrieval_instruction_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateRetrievalInstruction",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.update_retrieval_instruction_request.UpdateRetrievalInstructionRequest = {
            "retrieval_instruction_id": retrieval_instruction_id,
            "instruction": instruction,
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

    async def delete_retrieval_instruction(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        retrieval_instruction_version: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_numerical_version.RetrievalInstructionNumericalVersion"
        ] = None,
    ) -> "capo_bedrock_agent.types.delete_retrieval_instruction_response.DeleteRetrievalInstructionResponse":
        """<p>Deletes a retrieval instruction or a single version of it. Omit retrievalInstructionVersion to delete the retrieval instruction itself; the service rejects that request with ConflictException while the retrieval instruction has versions or while lastTransitionStatus is CREATING or UPDATING. Specify retrievalInstructionVersion to delete only that version; the retrieval instruction and its other versions are unaffected.</p>

        Args:
            retrieval_instruction_id (str): <p>The identifier of the retrieval instruction to delete.</p>
            retrieval_instruction_version (str, optional): <p>The version to delete. Omit this field to delete the retrieval instruction itself, which you can do only when it has no versions; while any version exists the service rejects the request with ConflictException. You cannot delete DRAFT on its own; deleting the retrieval instruction removes it.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_retrieval_instruction_request.DeleteRetrievalInstructionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_retrieval_instruction_response.DeleteRetrievalInstructionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_retrieval_instruction

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_retrieval_instruction.async_delete_retrieval_instruction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteRetrievalInstruction")
        )
        input_: capo_bedrock_agent.types.delete_retrieval_instruction_request.DeleteRetrievalInstructionRequest = {
            "retrieval_instruction_id": retrieval_instruction_id
        }
        if retrieval_instruction_version is not None:
            input_["retrieval_instruction_version"] = retrieval_instruction_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_retrieval_instructions(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        status: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_status.RetrievalInstructionStatus"
        ] = None,
        max_results: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_max_results.RetrievalInstructionMaxResults"
        ] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_retrieval_instructions_response.ListRetrievalInstructionsResponse":
        """<p>Lists the retrieval instructions in the caller's account. Results are paginated. Use the nextToken parameter to retrieve additional results.</p>

        Args:
            status (capo_bedrock_agent.types.retrieval_instruction_status.RetrievalInstructionStatus, optional): <p>Return only instructions with this availability status.</p>
            max_results (int, optional): <p>The maximum number of results to return in a single page. The effective upper bound is enforced service-side.</p>
            next_token (str, optional): <p>The pagination token from a previous ListRetrievalInstructions response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_retrieval_instructions_request.ListRetrievalInstructionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_retrieval_instructions_response.ListRetrievalInstructionsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_retrieval_instructions

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_retrieval_instructions.async_list_retrieval_instructions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.list_retrieval_instructions_response.ListRetrievalInstructionsResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.list_retrieval_instructions_response

            return capo_bedrock_agent.types.list_retrieval_instructions_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListRetrievalInstructions", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.list_retrieval_instructions_request.ListRetrievalInstructionsRequest = {}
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

    async def iter_list_retrieval_instructions(
        self,
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        status: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_status.RetrievalInstructionStatus"
        ] = None,
        max_results: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_max_results.RetrievalInstructionMaxResults"
        ] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.retrieval_instruction_summary.RetrievalInstructionSummary]":
        _token = next_token
        while True:
            _response = await self.list_retrieval_instructions(
                config_overrides=config_overrides,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("retrieval_instruction_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def create_retrieval_instruction_version(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        description: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_description.RetrievalInstructionDescription"
        ] = None,
        client_token: Optional[
            "capo_bedrock_agent.types.client_token.ClientToken"
        ] = None,
    ) -> "capo_bedrock_agent.types.create_retrieval_instruction_version_response.CreateRetrievalInstructionVersionResponse":
        """<p>Creates an immutable numbered version from the retrieval instruction's current reviewed content. The service creates the version synchronously.</p> <p>The service numbers versions from 1 and assigns them in order, never reusing a number.</p>

        Args:
            retrieval_instruction_id (str): <p>The identifier of the retrieval instruction to version.</p>
            description (str, optional): <p>A description of this version. Independent of the retrieval instruction's own description.</p>
            client_token (str, optional): <p>A caller-supplied token that makes a retried call return the version created by the first call rather than a second version. The window is 8 hours.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.create_retrieval_instruction_version_request.CreateRetrievalInstructionVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.create_retrieval_instruction_version_response.CreateRetrievalInstructionVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_retrieval_instruction_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.create_retrieval_instruction_version.async_create_retrieval_instruction_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_bedrock_agent.types.create_retrieval_instruction_version_request.CreateRetrievalInstructionVersionRequest",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_retrieval_instruction_version_request

            return capo_bedrock_agent.types.create_retrieval_instruction_version_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_bedrock_agent.types.create_retrieval_instruction_version_response.CreateRetrievalInstructionVersionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.create_retrieval_instruction_version_response

            return capo_bedrock_agent.types.create_retrieval_instruction_version_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateRetrievalInstructionVersion",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_bedrock_agent.types.create_retrieval_instruction_version_request.CreateRetrievalInstructionVersionRequest = {
            "retrieval_instruction_id": retrieval_instruction_id
        }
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

    async def list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_max_results.RetrievalInstructionMaxResults"
        ] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_retrieval_instruction_versions_response.ListRetrievalInstructionVersionsResponse":
        """<p>Lists the numbered versions of a retrieval instruction, newest first. DRAFT is not listed; read it with GetRetrievalInstruction without retrievalInstructionVersion. Results are paginated. Use the nextToken parameter to retrieve additional results.</p>

        Args:
            retrieval_instruction_id (str): <p>The identifier of the retrieval instruction whose versions to list.</p>
            max_results (int, optional): <p>Specifies the maximum number of versions to return in a single page. The service enforces the effective upper bound.</p>
            next_token (str, optional): <p>The pagination token from a previous ListRetrievalInstructionVersions response.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_retrieval_instruction_versions_request.ListRetrievalInstructionVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_retrieval_instruction_versions_response.ListRetrievalInstructionVersionsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_retrieval_instruction_versions

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_retrieval_instruction_versions.async_list_retrieval_instruction_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRetrievalInstructionVersions")
        )
        input_: capo_bedrock_agent.types.list_retrieval_instruction_versions_request.ListRetrievalInstructionVersionsRequest = {
            "retrieval_instruction_id": retrieval_instruction_id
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

    async def iter_list_retrieval_instruction_versions(
        self,
        retrieval_instruction_id: "capo_bedrock_agent.types.retrieval_instruction_id.RetrievalInstructionId",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional[
            "capo_bedrock_agent.types.retrieval_instruction_max_results.RetrievalInstructionMaxResults"
        ] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.retrieval_instruction_version_summary.RetrievalInstructionVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_retrieval_instruction_versions(
                retrieval_instruction_id=retrieval_instruction_id,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(
                _response, ("retrieval_instruction_version_summaries",)
            )
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        resource_arn: "capo_bedrock_agent.types.taggable_resources_arn.TaggableResourcesArn",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>List all the tags for the resource you specify.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource for which to list tags.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_bedrock_agent.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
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
        resource_arn: "capo_bedrock_agent.types.taggable_resources_arn.TaggableResourcesArn",
        *,
        tags: "capo_bedrock_agent.types.tags_map.TagsMap",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.tag_resource_response.TagResourceResponse":
        """<p>Associate tags with a resource. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-service.html">Tagging resources</a> in the Amazon Bedrock User Guide.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource to tag.</p>
            tags (dict[str, str]): <p>An object containing key-value pairs that define the tags to attach to the resource.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The number of requests exceeds the service quota. Resubmit your request later.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.tag_resource

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_bedrock_agent.types.tag_resource_request.TagResourceRequest = {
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
        resource_arn: "capo_bedrock_agent.types.taggable_resources_arn.TaggableResourcesArn",
        *,
        tag_keys: "capo_bedrock_agent.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.untag_resource_response.UntagResourceResponse":
        """<p>Remove tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource from which to remove tags.</p>
            tag_keys (list[str]): <p>A list of keys of the tags to remove from the resource.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.untag_resource

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_bedrock_agent.types.untag_resource_request.UntagResourceRequest = {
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

    async def delete_agent_version(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.numerical_version.NumericalVersion",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        skip_resource_in_use_check: Optional[bool] = None,
    ) -> "capo_bedrock_agent.types.delete_agent_version_response.DeleteAgentVersionResponse":
        """<p>Deletes a version of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent that the version belongs to.</p>
            agent_version (str): <p>The version of the agent to delete.</p>
            skip_resource_in_use_check (bool, optional): <p>By default, this value is <code>false</code> and deletion is stopped if the resource is in use. If you set it to <code>true</code>, the resource will be deleted even if the resource is in use.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.conflict_exception.ConflictException: <p>There was a conflict performing an operation.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.delete_agent_version_request.DeleteAgentVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.delete_agent_version_response.DeleteAgentVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.delete_agent_version.async_delete_agent_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentVersion")
        )
        input_: capo_bedrock_agent.types.delete_agent_version_request.DeleteAgentVersionRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
        }
        if skip_resource_in_use_check is not None:
            input_["skip_resource_in_use_check"] = skip_resource_in_use_check

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_version(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        agent_version: "capo_bedrock_agent.types.numerical_version.NumericalVersion",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
    ) -> "capo_bedrock_agent.types.get_agent_version_response.GetAgentVersionResponse":
        """<p>Gets details about a version of an agent.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            agent_version (str): <p>The version of the agent.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.get_agent_version_request.GetAgentVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.get_agent_version_response.GetAgentVersionResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_version

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.get_agent_version.async_get_agent_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_bedrock_agent.types.get_agent_version_response.GetAgentVersionResponse",
        ) -> dict[str, Any]:
            import capo_bedrock_agent.types.get_agent_version_response

            return (
                capo_bedrock_agent.types.get_agent_version_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAgentVersion", redact_output=_redact_output),
        )
        input_: capo_bedrock_agent.types.get_agent_version_request.GetAgentVersionRequest = {
            "agent_id": agent_id,
            "agent_version": agent_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_versions(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "capo_bedrock_agent.types.list_agent_versions_response.ListAgentVersionsResponse":
        """<p>Lists the versions of an agent and information about each version.</p>

        Args:
            agent_id (str): <p>The unique identifier of the agent.</p>
            max_results (int, optional): <p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>
            next_token (str, optional): <p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>

        Raises:
            capo_bedrock_agent.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because of missing access permissions.</p>
            capo_bedrock_agent.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred. Retry your request.</p>
            capo_bedrock_agent.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource Amazon Resource Name (ARN) was not found. Check the Amazon Resource Name (ARN) and try your request again.</p>
            capo_bedrock_agent.errors.throttling_exception.ThrottlingException: <p>The number of requests exceeds the limit. Resubmit your request later.</p>
            capo_bedrock_agent.errors.validation_exception.ValidationException: <p>Input validation failed. Check your request parameters and retry the request.</p>
            capo_bedrock_agent.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_bedrock_agent.types.list_agent_versions_request.ListAgentVersionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_bedrock_agent.types.list_agent_versions_response.ListAgentVersionsResponse"
        ]:
            import capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_versions

            (
                output,
                http_response,
            ) = await capo_bedrock_agent._operations.amazon_bedrock_agent_build_time_lambda.list_agent_versions.async_list_agent_versions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentVersions")
        )
        input_: capo_bedrock_agent.types.list_agent_versions_request.ListAgentVersionsRequest = {
            "agent_id": agent_id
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

    async def iter_list_agent_versions(
        self,
        agent_id: "capo_bedrock_agent.types.id.Id",
        *,
        config_overrides: Optional[AsyncBedrockAgentClientConfig] = None,
        max_results: Optional["capo_bedrock_agent.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_bedrock_agent.types.next_token.NextToken"] = None,
    ) -> "AsyncIterator[capo_bedrock_agent.types.agent_version_summary.AgentVersionSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_versions(
                agent_id=agent_id,
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("agent_version_summaries",))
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
