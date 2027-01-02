"""Generated from Smithy shape ``com.amazonaws.context#Context``."""

import uuid
import warnings
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_context._auth._signers
import capo_context._auth._sigv4
from capo_context._auth._identity import Credentials
from capo_context._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_context._auth._zapros_handler import AuthMiddleware
from capo_context._pagination import resolve_path as _resolve_path
from capo_context._services._aws_config import aaws_config
from capo_context._services._pipeline import (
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
    import capo_context.types.accept_curation_proposal_request
    import capo_context.types.accept_curation_proposal_response
    import capo_context.types.access_config
    import capo_context.types.access_control
    import capo_context.types.access_control_config
    import capo_context.types.acknowledgement_list
    import capo_context.types.activity
    import capo_context.types.agent_context_identifier
    import capo_context.types.agent_context_only_arn_list
    import capo_context.types.agent_context_summary
    import capo_context.types.agentic_retrieve_request
    import capo_context.types.agentic_retrieve_response
    import capo_context.types.agentic_retrieve_stream_request
    import capo_context.types.agentic_retrieve_stream_response
    import capo_context.types.analysis_configuration
    import capo_context.types.associate_curation_policy_request
    import capo_context.types.associate_curation_policy_response
    import capo_context.types.auto_reject_after_seconds
    import capo_context.types.cancel_ontology_induction_request
    import capo_context.types.cancel_ontology_induction_response
    import capo_context.types.cancel_task_request
    import capo_context.types.cancel_task_response
    import capo_context.types.change_set_id
    import capo_context.types.change_set_operation
    import capo_context.types.change_set_operation_list
    import capo_context.types.change_set_status
    import capo_context.types.change_set_summary
    import capo_context.types.change_set_version_integer
    import capo_context.types.client_token
    import capo_context.types.connection_identifier
    import capo_context.types.connection_mapping_list
    import capo_context.types.connection_summary
    import capo_context.types.create_agent_context_request
    import capo_context.types.create_agent_context_response
    import capo_context.types.create_change_set_request
    import capo_context.types.create_change_set_response
    import capo_context.types.create_connection_request
    import capo_context.types.create_connection_response
    import capo_context.types.create_curation_policy_request
    import capo_context.types.create_curation_policy_response
    import capo_context.types.create_curation_policy_version_request
    import capo_context.types.create_curation_policy_version_response
    import capo_context.types.create_ontology_request
    import capo_context.types.create_ontology_response
    import capo_context.types.curation_policy_id
    import capo_context.types.curation_policy_identifier_list
    import capo_context.types.curation_policy_revision
    import capo_context.types.curation_policy_status_filter
    import capo_context.types.curation_policy_summary
    import capo_context.types.curation_policy_version
    import capo_context.types.curation_proposal_id
    import capo_context.types.curation_proposal_revision
    import capo_context.types.curation_proposal_status
    import capo_context.types.curation_proposal_summary
    import capo_context.types.data_source_reference
    import capo_context.types.data_source_scope
    import capo_context.types.delete_agent_context_request
    import capo_context.types.delete_agent_context_response
    import capo_context.types.delete_connection_request
    import capo_context.types.delete_connection_response
    import capo_context.types.delete_curation_policy_request
    import capo_context.types.delete_curation_policy_response
    import capo_context.types.delete_ontology_induction_request
    import capo_context.types.delete_ontology_induction_response
    import capo_context.types.delete_ontology_request
    import capo_context.types.delete_ontology_response
    import capo_context.types.delete_resource_policy_request
    import capo_context.types.delete_resource_policy_response
    import capo_context.types.deletion_mode
    import capo_context.types.disassociate_curation_policy_request
    import capo_context.types.disassociate_curation_policy_response
    import capo_context.types.entity_resolution_config
    import capo_context.types.execute_sql_request
    import capo_context.types.execute_sql_response
    import capo_context.types.generic_node_id
    import capo_context.types.get_agent_context_request
    import capo_context.types.get_agent_context_response
    import capo_context.types.get_change_set_request
    import capo_context.types.get_change_set_response
    import capo_context.types.get_connection_request
    import capo_context.types.get_connection_response
    import capo_context.types.get_curation_policy_request
    import capo_context.types.get_curation_policy_response
    import capo_context.types.get_curation_proposal_request
    import capo_context.types.get_curation_proposal_response
    import capo_context.types.get_ontology_induction_request
    import capo_context.types.get_ontology_induction_response
    import capo_context.types.get_ontology_request
    import capo_context.types.get_ontology_response
    import capo_context.types.get_resource_policy_request
    import capo_context.types.get_resource_policy_response
    import capo_context.types.get_task_request
    import capo_context.types.get_task_response
    import capo_context.types.glue_connection_mapping_list
    import capo_context.types.ingestion_config
    import capo_context.types.list_agent_contexts_request
    import capo_context.types.list_agent_contexts_response
    import capo_context.types.list_change_set_operations_request
    import capo_context.types.list_change_set_operations_response
    import capo_context.types.list_change_sets_request
    import capo_context.types.list_change_sets_response
    import capo_context.types.list_connections_request
    import capo_context.types.list_connections_response
    import capo_context.types.list_curation_policies_request
    import capo_context.types.list_curation_policies_response
    import capo_context.types.list_curation_proposals_request
    import capo_context.types.list_curation_proposals_response
    import capo_context.types.list_ontologies_request
    import capo_context.types.list_ontologies_response
    import capo_context.types.list_ontology_inductions_request
    import capo_context.types.list_ontology_inductions_response
    import capo_context.types.list_tags_for_resource_request
    import capo_context.types.list_tags_for_resource_response
    import capo_context.types.list_tasks_request
    import capo_context.types.list_tasks_response
    import capo_context.types.max_results
    import capo_context.types.message_list
    import capo_context.types.neighbor_node
    import capo_context.types.ontology_identifier
    import capo_context.types.ontology_induction_identifier
    import capo_context.types.ontology_induction_input_config
    import capo_context.types.ontology_induction_prompt
    import capo_context.types.ontology_induction_summary
    import capo_context.types.ontology_name
    import capo_context.types.ontology_source
    import capo_context.types.ontology_source_format
    import capo_context.types.ontology_summary
    import capo_context.types.ontology_version_string
    import capo_context.types.pagination_token
    import capo_context.types.policy_text
    import capo_context.types.put_resource_policy_request
    import capo_context.types.put_resource_policy_response
    import capo_context.types.put_trace_request
    import capo_context.types.put_trace_response
    import capo_context.types.reject_curation_proposal_request
    import capo_context.types.reject_curation_proposal_response
    import capo_context.types.resource_name
    import capo_context.types.resource_policy
    import capo_context.types.resource_policy_resource_arn
    import capo_context.types.retrieval_configuration
    import capo_context.types.revision_id
    import capo_context.types.search_agent_context_request
    import capo_context.types.search_agent_context_response
    import capo_context.types.search_agent_context_result_entity
    import capo_context.types.search_agent_context_type
    import capo_context.types.search_filter
    import capo_context.types.search_query
    import capo_context.types.session_id
    import capo_context.types.sql_data_query
    import capo_context.types.start_ontology_induction_request
    import capo_context.types.start_ontology_induction_response
    import capo_context.types.start_task_request
    import capo_context.types.start_task_response
    import capo_context.types.stream_retrieval_configuration
    import capo_context.types.sync_schedule
    import capo_context.types.tag_key_list
    import capo_context.types.tag_map
    import capo_context.types.tag_resource_request
    import capo_context.types.tag_resource_response
    import capo_context.types.taggable_resource_arn
    import capo_context.types.task_description
    import capo_context.types.task_id
    import capo_context.types.task_input_configuration
    import capo_context.types.task_status
    import capo_context.types.task_summary
    import capo_context.types.task_type
    import capo_context.types.trace_analysis_config
    import capo_context.types.trace_document_list
    import capo_context.types.trace_format
    import capo_context.types.trace_metadata
    import capo_context.types.traversal_strategy
    import capo_context.types.traverse_agent_context_request
    import capo_context.types.traverse_agent_context_response
    import capo_context.types.trusted_identity_source_list
    import capo_context.types.untag_resource_request
    import capo_context.types.untag_resource_response
    import capo_context.types.update_agent_context_request
    import capo_context.types.update_agent_context_response
    import capo_context.types.update_change_set_request
    import capo_context.types.update_change_set_response
    import capo_context.types.update_connection_request
    import capo_context.types.update_connection_response
    import capo_context.types.update_curation_policy_request
    import capo_context.types.update_curation_policy_response
    import capo_context.types.user_defined_string
    import capo_context.types.workforce_sign_in_config


class AsyncContextClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncContextClient:
    """A client for the ``Context`` service.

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
        self._config = AsyncContextClientConfig(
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

    def _operation_options(
        self,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncContextClientConfig = config_overrides or {}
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

    async def accept_curation_proposal(
        self,
        *,
        curation_proposal_id: "capo_context.types.curation_proposal_id.CurationProposalId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        revision_id: "capo_context.types.curation_proposal_revision.CurationProposalRevision",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
    ) -> "capo_context.types.accept_curation_proposal_response.AcceptCurationProposalResponse":
        """<p>Accepts a curation proposal and applies its change to the agent context.</p>

        Args:
            curation_proposal_id (str): <p>The ID of the proposal to accept.</p>
            agent_context_id (str): <p>The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>
            revision_id (str): <p>The revisionId the curator observed. A mismatch means a stale view.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry with the same token returns the proposal's current state, and the same token used with another proposal returns a <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Accept a curation proposal
            The following example accepts a curation proposal that is waiting for review, using the revisionId from GetCurationProposal, so AWS Context applies its change set to the agent context.

            >>> await client.accept_curation_proposal(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', curation_proposal_id='cp-dc0af01d4ca5847e27d63a3e30a0c9c6', revision_id='7f3c2a1e-9b4d-4e6f-8a0c-2d5e7b9f1a3c', client_token='5e2b8d14-6c3a-4f7e-9b1d-0a4c6e8f2b3d')
            Accept a curation proposal with a stale revision, which fails with ConflictException
            The following example fails with a ConflictException because the proposal changed after the caller read it, so the revisionId in the request is no longer current.

            >>> await client.accept_curation_proposal(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', curation_proposal_id='cp-dc0af01d4ca5847e27d63a3e30a0c9c6', revision_id='0b2d4f6a-8c1e-4b3d-a5f7-9c1e3a5b7d9f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.accept_curation_proposal_request.AcceptCurationProposalRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.accept_curation_proposal_response.AcceptCurationProposalResponse"
        ]:
            import capo_context._operations.context.accept_curation_proposal

            (
                output,
                http_response,
            ) = await capo_context._operations.context.accept_curation_proposal.async_accept_curation_proposal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptCurationProposal")
        )
        input_: capo_context.types.accept_curation_proposal_request.AcceptCurationProposalRequest = {
            "curation_proposal_id": curation_proposal_id,
            "agent_context_id": agent_context_id,
            "revision_id": revision_id,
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

    async def agentic_retrieve(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        messages: "capo_context.types.message_list.MessageList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        session_id: Optional["capo_context.types.session_id.SessionId"] = None,
        analysis_configuration: Optional[
            "capo_context.types.analysis_configuration.AnalysisConfiguration"
        ] = None,
        retrieval_configuration: Optional[
            "capo_context.types.retrieval_configuration.RetrievalConfiguration"
        ] = None,
    ) -> "capo_context.types.agentic_retrieve_response.AgenticRetrieveResponse":
        """Retrieves ranked context from an agent context for a natural-language question, in a single response. Send the question as a user message in `messages` and read the ranked `retrievedContext`. AWS Context searches and traverses the agent context for you until it has gathered enough context or reaches `maxIterations`. Prefer this over SearchAgentContext when finding the context needs more than one search or hop. To stream progress and receive a generated answer, use AgenticRetrieveStream.

        Args:
            agent_context_id (str): The agent context to retrieve from, by its ID or ARN.
            messages (list[capo_context.types.message.Message]): The conversation, as an ordered list of turns. A single-question caller sends one user message. The list carries multi-turn history so a follow-up resolves against earlier turns.
            session_id (str, optional): Optional. A key that you supply to group related calls, for example the turns of one conversation, for trace storage and analysis. Grouping is per account, across agent contexts, so use a value that is unique to each conversation.
            analysis_configuration (capo_context.types.analysis_configuration.AnalysisConfiguration, optional): Optional controls for post-call analysis of the retrieval: whether its trace is stored for analysis.
            retrieval_configuration (capo_context.types.retrieval_configuration.RetrievalConfiguration, optional): Optional bounds and configuration for the agent loop.

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve context for a question about an agent context
            The following example asks which table holds customer orders and returns the retrieved context in a single response.

            >>> await client.agentic_retrieve(agent_context_id='ac-0123456789abcdef0123456789abcdef', session_id='sales-analytics-chat-0001', messages=[{'role': 'USER', 'content': 'Which table holds customer order data?'}], retrieval_configuration={'maxIterations': 10})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.agentic_retrieve_request.AgenticRetrieveRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.agentic_retrieve_response.AgenticRetrieveResponse"
        ]:
            import capo_context._operations.context.agentic_retrieve

            (
                output,
                http_response,
            ) = await capo_context._operations.context.agentic_retrieve.async_agentic_retrieve(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.agentic_retrieve_request.AgenticRetrieveRequest",
        ) -> dict[str, Any]:
            import capo_context.types.agentic_retrieve_request

            return capo_context.types.agentic_retrieve_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_context.types.agentic_retrieve_response.AgenticRetrieveResponse",
        ) -> dict[str, Any]:
            import capo_context.types.agentic_retrieve_response

            return capo_context.types.agentic_retrieve_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AgenticRetrieve",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_context.types.agentic_retrieve_request.AgenticRetrieveRequest = {
            "agent_context_id": agent_context_id,
            "messages": messages,
        }
        if session_id is not None:
            input_["session_id"] = session_id
        if analysis_configuration is not None:
            input_["analysis_configuration"] = analysis_configuration
        if retrieval_configuration is not None:
            input_["retrieval_configuration"] = retrieval_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    @asynccontextmanager
    async def agentic_retrieve_stream(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        messages: "capo_context.types.message_list.MessageList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        session_id: Optional["capo_context.types.session_id.SessionId"] = None,
        analysis_configuration: Optional[
            "capo_context.types.analysis_configuration.AnalysisConfiguration"
        ] = None,
        retrieval_configuration: Optional[
            "capo_context.types.stream_retrieval_configuration.StreamRetrievalConfiguration"
        ] = None,
    ) -> "AsyncGenerator[capo_context.types.agentic_retrieve_stream_response.AgenticRetrieveStreamResponse]":
        """<p>Answers a natural-language question against an agent context and streams the work as it happens. The response is an event stream that contains progress events while AWS Context searches the agent context, the answer in chunks as it is generated, and a final result. The final result contains the answer and the ranked retrieved context.</p>

        Args:
            agent_context_id (str): <p>The agent context to retrieve from, by its ID or ARN.</p>
            messages (list[capo_context.types.message.Message]): <p>The conversation, as an ordered list of turns. A single-question caller sends one user message. The list carries multi-turn history so a follow-up resolves against earlier turns.</p>
            session_id (str, optional): <p>Optional. A key that you supply to group related calls, for example the turns of one conversation, for trace storage and analysis. Grouping is per account, across agent contexts, so use a value that is unique to each conversation.</p>
            analysis_configuration (capo_context.types.analysis_configuration.AnalysisConfiguration, optional): <p>Optional controls for post-call analysis of the retrieval: whether its trace is stored for analysis. Trace events are streamed either way.</p>
            retrieval_configuration (capo_context.types.stream_retrieval_configuration.StreamRetrievalConfiguration, optional): <p>Optional bounds and configuration for the agent loop.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Ask a question about an agent context
            The following example asks which table holds customer orders. The response is an event stream; this example shows only its final result event, which carries the answer, the retrieved context, and a citation.

            >>> await client.agentic_retrieve_stream(agent_context_id='ac-0123456789abcdef0123456789abcdef', session_id='sales-analytics-chat-0001', messages=[{'role': 'USER', 'content': 'Which table holds customer order data?'}], retrieval_configuration={'maxIterations': 10})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.agentic_retrieve_stream_request.AgenticRetrieveStreamRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.agentic_retrieve_stream_response.AgenticRetrieveStreamResponse"
        ]:
            import capo_context._operations.context.agentic_retrieve_stream

            (
                output,
                http_response,
            ) = await capo_context._operations.context.agentic_retrieve_stream.async_agentic_retrieve_stream(
                req.options, req.input
            )
            awatch_event_stream(output, "stream", req.options)
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.agentic_retrieve_stream_request.AgenticRetrieveStreamRequest",
        ) -> dict[str, Any]:
            import capo_context.types.agentic_retrieve_stream_request

            return capo_context.types.agentic_retrieve_stream_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_context.types.agentic_retrieve_stream_response.AgenticRetrieveStreamResponse",
        ) -> dict[str, Any]:
            import capo_context.types.agentic_retrieve_stream_response

            return (
                capo_context.types.agentic_retrieve_stream_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "AgenticRetrieveStream",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_context.types.agentic_retrieve_stream_request.AgenticRetrieveStreamRequest = {
            "agent_context_id": agent_context_id,
            "messages": messages,
        }
        if session_id is not None:
            input_["session_id"] = session_id
        if analysis_configuration is not None:
            input_["analysis_configuration"] = analysis_configuration
        if retrieval_configuration is not None:
            input_["retrieval_configuration"] = retrieval_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def associate_curation_policy(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.associate_curation_policy_response.AssociateCurationPolicyResponse":
        """<p>Associates a curation policy with an agent context. The agent context enforces the policy's latest published version, including versions published later. Returns the association.</p>

        Args:
            agent_context_id (str): <p>The agent context, by its ID or ARN.</p>
            curation_policy_id (str): <p>The ID of the curation policy to associate with the agent context. If the policy doesn't exist in your account, the request fails with <code>ResourceNotFoundException</code>. If it was deleted, the request fails with <code>ConflictException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Associate a curation policy with an agent context
            The following example associates a curation policy with an agent context, which then enforces the policy's latest published version.

            >>> await client.associate_curation_policy(agent_context_id='ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d', curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.associate_curation_policy_request.AssociateCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.associate_curation_policy_response.AssociateCurationPolicyResponse"
        ]:
            import capo_context._operations.context.associate_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.associate_curation_policy.async_associate_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssociateCurationPolicy")
        )
        input_: capo_context.types.associate_curation_policy_request.AssociateCurationPolicyRequest = {
            "agent_context_id": agent_context_id,
            "curation_policy_id": curation_policy_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_ontology_induction(
        self,
        *,
        ontology_induction_id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.cancel_ontology_induction_response.CancelOntologyInductionResponse":
        """<p>Cancels an ontology induction that is still <code>INDUCING</code>. The induction's status changes to <code>CANCELLED</code>, and no ontology is created.</p>

        Args:
            ontology_induction_id (str): <p>The ID or Amazon Resource Name (ARN) of the ontology induction to cancel.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel an ontology induction
            The following example cancels an ontology induction that is still INDUCING, so no ontology is created.

            >>> await client.cancel_ontology_induction(ontology_induction_id='oi-9e8d7c6b5a4f4e3d8c2b1a0f9e8d7c6b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.cancel_ontology_induction_request.CancelOntologyInductionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.cancel_ontology_induction_response.CancelOntologyInductionResponse"
        ]:
            import capo_context._operations.context.cancel_ontology_induction

            (
                output,
                http_response,
            ) = await capo_context._operations.context.cancel_ontology_induction.async_cancel_ontology_induction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CancelOntologyInduction")
        )
        input_: capo_context.types.cancel_ontology_induction_request.CancelOntologyInductionRequest = {
            "ontology_induction_id": ontology_induction_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def cancel_task(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        task_id: "capo_context.types.task_id.TaskId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.cancel_task_response.CancelTaskResponse":
        """<p>Cancels a task that is <code>PENDING</code> or <code>IN_PROGRESS</code>. The task moves to <code>CANCELLING</code>, and then to <code>CANCELLED</code> when it stops. AWS Context keeps the change sets that the task already created. Canceling a <code>CANCELLED</code> task returns it unchanged. Canceling a <code>CANCELLING</code> task returns it unchanged, unless the task's work has already stopped, in which case the cancel completes and the task is returned as <code>CANCELLED</code>. Canceling a <code>COMPLETED</code> or <code>FAILED</code> task fails with <code>ConflictException</code>.</p>

        Args:
            agent_context_id (str): <p>The agent context, as an ID or ARN.</p>
            task_id (str): <p>The ID of the task to cancel.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Cancel a running task
            The following example cancels a verified queries import task that is in progress, which moves it to CANCELLING.

            >>> await client.cancel_task(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', task_id='task-2c7f5e9a1d3b4a68b4e2f0c9d8a7e153')
            Cancel a task that has already completed, which fails with ConflictException
            The following example tries to cancel a task that is COMPLETED, which fails with ConflictException.

            >>> await client.cancel_task(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', task_id='task-6e2b9f1c4a7d4e38b5c0a9f2d7e1b364')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.cancel_task_request.CancelTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.cancel_task_response.CancelTaskResponse"
        ]:
            import capo_context._operations.context.cancel_task

            (
                output,
                http_response,
            ) = await capo_context._operations.context.cancel_task.async_cancel_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.cancel_task_response.CancelTaskResponse",
        ) -> dict[str, Any]:
            import capo_context.types.cancel_task_response

            return capo_context.types.cancel_task_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CancelTask", redact_output=_redact_output),
        )
        input_: capo_context.types.cancel_task_request.CancelTaskRequest = {
            "agent_context_id": agent_context_id,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_agent_context(
        self,
        *,
        connection_mappings: "capo_context.types.connection_mapping_list.ConnectionMappingList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        name: Optional["capo_context.types.resource_name.ResourceName"] = None,
        description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        trace_analysis_config: Optional[
            "capo_context.types.trace_analysis_config.TraceAnalysisConfig"
        ] = None,
        workforce_sign_in_config: Optional[
            "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
        ] = None,
        entity_resolution_config: Optional[
            "capo_context.types.entity_resolution_config.EntityResolutionConfig"
        ] = None,
        trusted_identity_sources: Optional[
            "capo_context.types.trusted_identity_source_list.TrustedIdentitySourceList"
        ] = None,
        tags: Optional["capo_context.types.tag_map.TagMap"] = None,
        curation_policy_ids: Optional[
            "capo_context.types.curation_policy_identifier_list.CurationPolicyIdentifierList"
        ] = None,
    ) -> "capo_context.types.create_agent_context_response.CreateAgentContextResponse":
        """<p>Creates an agent context over one or more connections. Creation is asynchronous. GetAgentContext returns its status.</p>

        Args:
            client_token (str, optional): <p>Client idempotency token. The AWS SDKs generate one when it is absent. An identical request with the same token returns the existing agent context. The same token with a different request returns ValidationException. <code>trustedIdentitySources</code> with the same entries in another order is the same request.</p>
            name (str, optional): <p>Optional. The name of the agent context. If you omit it, the name is <code>default</code>. You can change it later with UpdateAgentContext.</p>
            description (str, optional): <p>Optional human-readable description of the agent context. An empty string is the same as none.</p>
            connection_mappings (list[capo_context.types.connection_mapping.ConnectionMapping]): <p>The connection mappings for this agent context, up to 20. CreateAgentContext requires at least one: an empty list returns <code>ValidationException</code>. Each entry binds a connection to one or more ontologies, optionally scoped by a data filter, extraction depth, and path segments. Each referenced connection must exist, be owned by your account, and be <code>ACTIVE</code>. Order is significant. When several connections reach the same AWS Glue Data Catalog table, AWS Context tries the connection mapped first, with its own access, and then the next.</p>
            trace_analysis_config (capo_context.types.trace_analysis_config.TraceAnalysisConfig, optional): <p>The agent context's trace analysis settings. Optional. You can change it with UpdateAgentContext.</p>
            workforce_sign_in_config (capo_context.types.workforce_sign_in_config.WorkforceSignInConfig, optional): <p>Optional workforce sign-in settings. A config with <code>signInUrl</code> turns sign-in on (<code>status</code> defaults to ENABLED). <code>status</code> ENABLED without <code>signInUrl</code> is a ValidationException. You can change it with UpdateAgentContext.</p>
            entity_resolution_config (capo_context.types.entity_resolution_config.EntityResolutionConfig, optional): <p>Optional entity resolution settings. When the config or its <code>status</code> is absent, <code>status</code> reads ENABLED. You can change it with UpdateAgentContext.</p>
            trusted_identity_sources (list[capo_context.types.trusted_identity_source.TrustedIdentitySource], optional): <p>Optional identity sources to trust in addition to your account. At most 100 unique entries, each with exactly one member. Order is not significant. An empty list and an absent member are the same value: only your account is trusted. You can change it with UpdateAgentContext.</p>
            tags (dict[str, str], optional): <p>Tags to add to the agent context when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new agent context. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>
            curation_policy_ids (list[str], optional): <p>Curation policies to associate with the new agent context, as IDs or ARNs, instead of the default curation policies. If you omit it or the list is empty, AWS Context associates the default curation policies. Each policy must be <code>ACTIVE</code> and owned by your account, and you need <code>context:AssociateCurationPolicy</code> permission on each. AWS Context checks both again on a <code>clientToken</code> retry. If a policy doesn't exist, the request fails with <code>ResourceNotFoundException</code>. If one has been deleted, it fails with <code>ConflictException</code>. Change the policies later with AssociateCurationPolicy and DisassociateCurationPolicy.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an agent context
            The following example creates an agent context over one AWS Glue Data Catalog connection, scoped to the sales database and mapped to the AWS managed Data ontology.

            >>> await client.create_agent_context(client_token='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='sales-analytics', description='Sales pipeline and revenue tables for the analytics agents.', connection_mappings=[{'connectionId': 'conn-7b1e4d9a2c6f4b08a3e5d1c9f2a6b4e7', 'ontologyMappings': [{'ontologyId': 'arn:aws:context:us-east-1::ontology/data'}], 'pathSegments': [{'level': 'glueDatabase', 'id': 'sales'}]}], tags={'team': 'sales-analytics'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_agent_context_request.CreateAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_agent_context_response.CreateAgentContextResponse"
        ]:
            import capo_context._operations.context.create_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_agent_context.async_create_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateAgentContext")
        )
        input_: capo_context.types.create_agent_context_request.CreateAgentContextRequest = {
            "connection_mappings": connection_mappings
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if trace_analysis_config is not None:
            input_["trace_analysis_config"] = trace_analysis_config
        if workforce_sign_in_config is not None:
            input_["workforce_sign_in_config"] = workforce_sign_in_config
        if entity_resolution_config is not None:
            input_["entity_resolution_config"] = entity_resolution_config
        if trusted_identity_sources is not None:
            input_["trusted_identity_sources"] = trusted_identity_sources
        if tags is not None:
            input_["tags"] = tags
        if curation_policy_ids is not None:
            input_["curation_policy_ids"] = curation_policy_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_change_set(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        operations: "capo_context.types.change_set_operation_list.ChangeSetOperationList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        access_control_config: Optional[
            "capo_context.types.access_control_config.AccessControlConfig"
        ] = None,
    ) -> "capo_context.types.create_change_set_response.CreateChangeSetResponse":
        r"""<p>Proposes a change to an agent context, as ChangeSetOperation items (the same items that ListChangeSetOperations returns), each setting one of <code>put</code>, <code>update</code>, or <code>delete</code>.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry with the same token returns the same change set.</p>
            access_control_config (capo_context.types.access_control_config.AccessControlConfig, optional): <p>Who can read the nodes that this change set writes. AWS Context refuses it on a change set that only deletes. If you omit it, every reader of the agent context can read a node that the change creates, and every other node keeps its access control. If you specify it, it replaces the access control of every node that the change set writes, and an absent or empty <code>accessControlList</code> lets nobody read them.</p>
            agent_context_id (str): <p>The agent context to change, by its ID or ARN.</p>
            operations (list[capo_context.types.change_set_operation.ChangeSetOperation]): <p>The operations to write, each a <code>ChangeSetOperation</code>, from 1 to 1,000. If the list is empty or names the same entity twice, the request fails with <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create or replace the retrieval instructions
            The following example creates or replaces the retrieval instructions of an agent context with one update operation on the fixed instructions node. No curation policy holds direct changes, so AWS Context applies the change set right away.

            >>> await client.create_change_set(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', client_token='3d5f7a9c-1e2b-4d6f-8a0c-4e6b8d0f2a5c', operations=[{'update': {'entity': {'nodeId': 'https://ontology.context.aws.dev/retrievalInstruction:default'}, 'properties': {'nodeType': {'stringValue': 'AWS::CONTEXT::RETRIEVAL_INSTRUCTION'}, 'retrievalInstructionId': {'stringValue': 'default'}, 'retrievalInstructionText': {'stringValue': '# Rules for every query\n- If two sources disagree, use the most recent one.'}}}}])
            Create a relationship in a change set that only one group can read
            The following example adds a relationship between two existing concepts. Because the request specifies accessControlConfig, only members of the group can read the change set's operations, and the change set is ACL_RESTRICTED. The relationship itself is visible to anyone who can read both concepts. AWS Context applies the change set right away because no curation policy holds it.

            >>> await client.create_change_set(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', client_token='6f8b0d2a-4c6e-4a8b-9d1f-5b7d9f1a3c6e', access_control_config={'accessControlList': [{'access': 'ALLOW', 'principalId': '94a8f4e8-60d1-70a4-b2c3-1f5e9d7c3a20', 'principalType': 'GROUP'}]}, operations=[{'put': {'entity': {'edgeId': {'from': 'concept:forecast-margin', 'to': 'concept:gross-margin'}}, 'properties': {'edgeType': {'stringValue': 'AWS::CONTEXT::RELATED_TO'}}}}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_change_set_request.CreateChangeSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_change_set_response.CreateChangeSetResponse"
        ]:
            import capo_context._operations.context.create_change_set

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_change_set.async_create_change_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.create_change_set_request.CreateChangeSetRequest",
        ) -> dict[str, Any]:
            import capo_context.types.create_change_set_request

            return capo_context.types.create_change_set_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateChangeSet", redact_input=_redact_input),
        )
        input_: capo_context.types.create_change_set_request.CreateChangeSetRequest = {
            "agent_context_id": agent_context_id,
            "operations": operations,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if access_control_config is not None:
            input_["access_control_config"] = access_control_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_connection(
        self,
        *,
        name: "capo_context.types.resource_name.ResourceName",
        data_source: "capo_context.types.data_source_reference.DataSourceReference",
        ingestion_config: "capo_context.types.ingestion_config.IngestionConfig",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        scope: Optional["capo_context.types.data_source_scope.DataSourceScope"] = None,
        access_config: Optional["capo_context.types.access_config.AccessConfig"] = None,
        sync_schedule: Optional["capo_context.types.sync_schedule.SyncSchedule"] = None,
        glue_connection_mappings: Optional[
            "capo_context.types.glue_connection_mapping_list.GlueConnectionMappingList"
        ] = None,
        publish: Optional[bool] = None,
        acknowledgements: Optional[
            "capo_context.types.acknowledgement_list.AcknowledgementList"
        ] = None,
        tags: Optional["capo_context.types.tag_map.TagMap"] = None,
    ) -> "capo_context.types.create_connection_response.CreateConnectionResponse":
        """<p>Creates a connection to a data source, such as an AWS Glue Data Catalog, an Amazon Bedrock knowledge base, or a third-party data catalog through an AWS Glue connection. GetConnection returns the connection's status.</p>

        Args:
            client_token (str, optional): <p>A client idempotency token. It is optional, so the AWS SDKs can generate it automatically and reuse it on retries. A retry with an identical request returns the original connection. A different request returns <code>ValidationException</code>. <code>acknowledgements</code>, <code>tags</code> and, once the connection is <code>ACTIVE</code>, <code>publish</code> are not compared with the original request. A create refused for a missing acknowledgement records no token.</p>
            name (str): <p>The name of the connection. Required. You can change it later with UpdateConnection. Starts with a letter and contains 3–63 ASCII letters, digits, and hyphens.</p>
            data_source (capo_context.types.data_source_reference.DataSourceReference): <p>The external data source that this connection binds to: its <code>type</code> and <code>location.arn</code>. The ARN must be in your account, except for <code>GLUE_DATA_CATALOG</code>, where it can name a catalog or an AWS Glue connection in another account.</p> <ul> <li> <p> <code>GLUE_DATA_CATALOG</code> - An AWS Glue Data Catalog ARN (<code>:catalog</code> or <code>:catalog/&lt;path&gt;</code>), or the ARN of an existing AWS Glue connection (<code>:connection/&lt;name&gt;</code>) for a federated AWS data source such as Amazon Redshift or Amazon RDS. The AWS Glue connection must be a unified connection (ConnectionSchemaVersion 2) in your partition and Region that you can read. You can't specify <code>scope</code> with an AWS Glue connection ARN. While AWS Glue is still validating the connection, the request fails with <code>ConflictException</code>. If its validation failed, the request fails with <code>AccessDeniedException</code>.</p> </li> <li> <p> <code>DATABRICKS</code> or <code>SNOWFLAKE</code> - The ARN of an existing AWS Glue connection whose AWS Glue ConnectionType matches <code>type</code>. AWS Context validates its Credential Broker settings, if present, and doesn't store them.</p> </li> </ul>
            scope (capo_context.types.data_source_scope.DataSourceScope, optional): <p>Optional hierarchical subset of the data source to ingest. Absent means the whole source. A DATABRICKS scope names at most one <code>databricksCatalog</code>, and a SNOWFLAKE scope one <code>snowflakeDatabase</code>. A GLUE_DATA_CATALOG scope can select by service with a <code>glueService</code> segment (see <code>DataSourceScope</code>). An unknown service name, a repeated or misplaced <code>glueService</code> segment, a later level of another service, or <code>glueService</code> on another connection type returns ValidationException.</p>
            access_config (capo_context.types.access_config.AccessConfig, optional): <p>The access configuration for the data source, which names the AWS Identity and Access Management (IAM) role for data access. Optional.</p> <p>For <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code>, <code>iamRole</code> is the IAM role that AWS Context assumes to read the source and the AWS Glue connections in <code>glueConnectionMappings</code>. If you omit <code>accessConfig</code> or set no variant, AWS Context reads them with your own credentials. This applies whether the source is in your account or another account. For a source in another account, AWS Context checks when it creates the connection that <code>iamRole</code> can read the source, and the request fails if it can't. A source in another account with no <code>iamRole</code> isn't checked when the connection is created. An <code>accessConfig</code> with no variant is stored as absent and is not returned on the connection.</p> <p>For <code>DATABRICKS</code> and <code>SNOWFLAKE</code>, AWS Glue reads the source with the <code>ROLE_ARN</code> of the AWS Glue connection in <code>dataSource</code>, not with <code>accessConfig</code>. For these types, <code>accessConfig</code> is reserved for other roles.</p>
            sync_schedule (capo_context.types.sync_schedule.SyncSchedule, optional): <p>How often AWS Context re-syncs a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> source. If you omit it, the default is <code>DAILY</code>. Not accepted for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections. You can change it with UpdateConnection.</p>
            ingestion_config (capo_context.types.ingestion_config.IngestionConfig): <p>The ingestion configuration: the IAM role that a data producer (AWS Glue Data Catalog or Amazon Bedrock knowledge base) assumes to push data into this connection's agent contexts. It is separate from <code>accessConfig</code>, which names the role that AWS Context assumes to read the source. Required, because a connection can't ingest data without a role that its data producer can assume. You must have <code>iam:PassRole</code> permission to pass this role to the data producer, and the role must be in your account.</p>
            glue_connection_mappings (list[capo_context.types.glue_connection_mapping.GlueConnectionMapping], optional): <p>The AWS Glue connection to use for each <code>redshiftNamespace</code>, each <code>rdsInstance</code> and <code>rdsDatabase</code> pair, or each <code>snowflakeDatabase</code> in <code>scope</code>, keyed by <code>path</code>. Optional. You can specify 0–20 entries. The following rules apply:</p> <ul> <li> <p>Once an entry names a level, every resource of that level in <code>scope</code> needs an entry. While an entry names <code>rdsInstance</code>, every selector that names an <code>rdsInstance</code> must also name its <code>rdsDatabase</code>.</p> </li> <li> <p> <code>redshiftNamespace</code> and <code>rdsInstance</code> entries require <code>dataSource</code> to be an AWS Glue Data Catalog ARN. <code>accessConfig.iamRole</code> is optional.</p> </li> <li> <p> <code>snowflakeDatabase</code> entries require <code>dataSource</code> to be an AWS Glue connection ARN.</p> </li> <li> <p>While any entry is present, <code>scope</code> cannot contain a selector that names only a catalog or a <code>glueService</code>, because such a selector covers every resource of the catalog or service. Otherwise, a selector with a <code>glueService</code> segment follows these rules as it would without that segment. An entry's <code>path</code> never names <code>glueService</code>.</p> </li> <li> <p>A selector that names only <code>glueService</code> <code>REDSHIFT</code> or <code>RDS</code>, with no namespace or instance, cannot be combined with any entry. Such a connection reads only the service's metadata, and you cannot query its data.</p> </li> </ul>
            publish (bool, optional): <p>Specifies whether to configure catalog synchronization and wait for it to be provisioned during this call. If you omit it, the default is <code>true</code>. For a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> connection, <code>false</code> validates only the AWS Glue connection. The connection is returned as <code>CREATING</code> with <code>subStatus</code> <code>GLUE_CONNECTION_VALIDATED</code>, and you publish it later by calling UpdateConnection with <code>publish</code> set to <code>true</code>. Ignored for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections, which have no sync job.</p>
            acknowledgements (list[str], optional): <p>The conditions that you acknowledge AWS Context can't honor. Specify <code>CUSTOMER_MANAGED_KEY</code> when the knowledge base is encrypted with an AWS KMS customer managed key and you accept that AWS Context stores the ingested data under AWS owned keys. If you omit it, creating a connection to such a knowledge base fails with <code>ValidationException</code>. An unknown or repeated value also fails with <code>ValidationException</code>.</p>
            tags (dict[str, str], optional): <p>Tags to add to the connection when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new connection. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a connection to an AWS Glue Data Catalog
            The following example creates a connection to the sales_db database in the AWS Glue Data Catalog of account 111122223333, with a role that AWS Context assumes to read the catalog and a role that the data producer assumes to push data. An AWS Glue Data Catalog connection is ACTIVE as soon as CreateConnection returns.

            >>> await client.create_connection(name='sales-analytics', data_source={'type': 'GLUE_DATA_CATALOG', 'location': {'arn': 'arn:aws:glue:us-east-1:111122223333:catalog'}}, scope={'selectors': [{'path': [{'level': 'glueCatalog', 'id': 'arn:aws:glue:us-east-1:111122223333:catalog'}, {'level': 'glueDatabase', 'id': 'sales_db'}]}]}, access_config={'iamRole': {'roleArn': 'arn:aws:iam::111122223333:role/ContextGlueReadRole'}}, ingestion_config={'roleArn': 'arn:aws:iam::111122223333:role/ContextIngestionRole'}, tags={'team': 'sales-analytics'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_connection_request.CreateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_connection_response.CreateConnectionResponse"
        ]:
            import capo_context._operations.context.create_connection

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_connection.async_create_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateConnection")
        )
        input_: capo_context.types.create_connection_request.CreateConnectionRequest = {
            "name": name,
            "data_source": data_source,
            "ingestion_config": ingestion_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if scope is not None:
            input_["scope"] = scope
        if access_config is not None:
            input_["access_config"] = access_config
        if sync_schedule is not None:
            input_["sync_schedule"] = sync_schedule
        if glue_connection_mappings is not None:
            input_["glue_connection_mappings"] = glue_connection_mappings
        if publish is not None:
            input_["publish"] = publish
        if acknowledgements is not None:
            input_["acknowledgements"] = acknowledgements
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_curation_policy(
        self,
        *,
        name: "capo_context.types.resource_name.ResourceName",
        policy_document: "capo_context.types.policy_text.PolicyText",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        auto_reject_after_seconds: Optional[
            "capo_context.types.auto_reject_after_seconds.AutoRejectAfterSeconds"
        ] = None,
        tags: Optional["capo_context.types.tag_map.TagMap"] = None,
    ) -> "capo_context.types.create_curation_policy_response.CreateCurationPolicyResponse":
        r"""<p>Creates a curation policy, which decides which changes to an agent context are held for review as curation proposals instead of applied automatically. The policy starts as an unpublished draft. The agent contexts associated with it enforce it once CreateCurationPolicyVersion publishes it.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry with the same token and the same parameters returns the curation policy that the first request created. If you don't specify one, the AWS SDKs generate one.</p>
            name (str): <p>The name of the curation policy. 3 to 63 characters: it must start with a letter and can contain only ASCII letters, digits, and hyphens.</p>
            description (str, optional): <p>A description of the curation policy. Up to 1,024 characters, with no control characters.</p>
            policy_document (str): <p>The policy's rules, as a Cedar policy document.</p>
            auto_reject_after_seconds (int, optional): <p>The number of seconds that a curation proposal held for review under this policy can wait for a decision before it is rejected automatically. Valid range: 86,400 (1 day) to 15,552,000 (180 days). If you omit it, proposals held under this policy are never rejected automatically.</p>
            tags (dict[str, str], optional): <p>Tags to add to the curation policy when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new curation policy. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a curation policy
            The following example creates a curation policy that holds change sets that trace analysis generates for review, and rejects a held proposal after 7 days without a decision.

            >>> await client.create_curation_policy(name='hold-trace-analysis-changes', description='Holds changes that trace analysis generates for review before they are applied.', policy_document='forbid (\n    principal,\n    action == AWS::Context::Action::"PublishChangeSet",\n    resource is AWS::Context::ChangeSet\n)\nwhen { resource has generatedBy && resource.generatedBy == AWS::Context::Activity::"TRACE_ANALYSIS" };', auto_reject_after_seconds=604800, tags={'team': 'sales-analytics'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_curation_policy_request.CreateCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_curation_policy_response.CreateCurationPolicyResponse"
        ]:
            import capo_context._operations.context.create_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_curation_policy.async_create_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCurationPolicy")
        )
        input_: capo_context.types.create_curation_policy_request.CreateCurationPolicyRequest = {
            "name": name,
            "policy_document": policy_document,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if auto_reject_after_seconds is not None:
            input_["auto_reject_after_seconds"] = auto_reject_after_seconds
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_curation_policy_version(
        self,
        *,
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        revision_id: "capo_context.types.curation_policy_revision.CurationPolicyRevision",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
    ) -> "capo_context.types.create_curation_policy_version_response.CreateCurationPolicyVersionResponse":
        """<p>Publishes a curation policy's working copy as a new, immutable version. The agent contexts associated with the policy start enforcing the new version. Returns the updated policy.</p>

        Args:
            client_token (str, optional): <p>A token that makes a retry safe. A retry with the same token and the same parameters returns the current policy instead of creating another version. A token used with different parameters is a ValidationException, checked first, and a retry with the same parameters after the policy was deleted is a ConflictException. Required at run time. The AWS SDKs generate one.</p>
            curation_policy_id (str): <p>The ID of the curation policy to publish a new version of.</p>
            revision_id (str): <p>The <code>revisionId</code> of the working copy to publish, as last read. A working copy whose revision has since advanced is a ConflictException.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Publish a curation policy
            The following example publishes the working copy of a draft curation policy as version 1, so the agent contexts associated with the policy start enforcing it.

            >>> await client.create_curation_policy_version(curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e', revision_id='8f14e45f-ceea-4e7a-9b1d-2c3a4b5c6d7e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_curation_policy_version_request.CreateCurationPolicyVersionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_curation_policy_version_response.CreateCurationPolicyVersionResponse"
        ]:
            import capo_context._operations.context.create_curation_policy_version

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_curation_policy_version.async_create_curation_policy_version(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateCurationPolicyVersion")
        )
        input_: capo_context.types.create_curation_policy_version_request.CreateCurationPolicyVersionRequest = {
            "curation_policy_id": curation_policy_id,
            "revision_id": revision_id,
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

    async def create_ontology(
        self,
        *,
        name: "capo_context.types.ontology_name.OntologyName",
        source_format: "capo_context.types.ontology_source_format.OntologySourceFormat",
        source: "capo_context.types.ontology_source.OntologySource",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        tags: Optional["capo_context.types.tag_map.TagMap"] = None,
    ) -> "capo_context.types.create_ontology_response.CreateOntologyResponse":
        r"""<p>Creates an ontology from an OWL ontology document. An ontology defines the types of nodes and edges in an agent context. Returns the new ontology's ID and ARN.</p>

        Args:
            client_token (str, optional): <p>Client idempotency token. A reused token with an identical request returns the existing ontology with no second write. A reused token with a different request (any member differs, for example <code>name</code>, <code>description</code>, <code>sourceFormat</code>, or <code>source</code>) is a ValidationException naming <code>clientToken</code>, never a ConflictException. The AWS SDKs generate the token automatically. A request that arrives without a token is a ValidationException.</p>
            name (str): <p>Friendly display name for the ontology (for example, "Sales Org"). AWS Context assigns the ontology its opaque ID. This name is a non-unique label. You can rename the ontology in the AWS Context console.</p>
            description (str, optional): <p>Optional description of the ontology. Part of the idempotency comparison on a replay.</p>
            source_format (capo_context.types.ontology_source_format.OntologySourceFormat): <p>The format of <code>source</code>. The only supported value is <code>TURTLE</code>.</p>
            source (str): <p>An OWL ontology to derive the template from, in <code>sourceFormat</code>.</p>
            tags (dict[str, str], optional): <p>Tags to add to the ontology when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new ontology. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an ontology
            The following example creates an ontology from a Turtle (OWL) document that defines customers, orders, and the relationship between them.

            >>> await client.create_ontology(client_token='3f1c9a2e-5b7d-4e8f-9a0b-1c2d3e4f5a6b', name='sales-analytics', description='Customers and the orders they place.', source_format='TURTLE', source='@prefix ex: <http://example.com/sales#> .\n@prefix owl: <http://www.w3.org/2002/07/owl#> .\n@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .\n@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .\n\n<http://example.com/sales> a owl:Ontology .\n\nex:Customer a owl:Class ;\n  rdfs:label "Customer" ;\n  rdfs:comment "A person or company that places orders." .\n\nex:Order a owl:Class ;\n  rdfs:label "Order" ;\n  rdfs:comment "A purchase that a customer places." .\n\nex:customerId a owl:DatatypeProperty ;\n  rdfs:domain ex:Customer ;\n  rdfs:range xsd:string .\n\nex:orderId a owl:DatatypeProperty ;\n  rdfs:domain ex:Order ;\n  rdfs:range xsd:string .\n\nex:placedOrder a owl:ObjectProperty ;\n  rdfs:label "placed order" ;\n  rdfs:domain ex:Customer ;\n  rdfs:range ex:Order .\n', tags={'team': 'analytics'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.create_ontology_request.CreateOntologyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.create_ontology_response.CreateOntologyResponse"
        ]:
            import capo_context._operations.context.create_ontology

            (
                output,
                http_response,
            ) = await capo_context._operations.context.create_ontology.async_create_ontology(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.create_ontology_request.CreateOntologyRequest",
        ) -> dict[str, Any]:
            import capo_context.types.create_ontology_request

            return capo_context.types.create_ontology_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_context.types.create_ontology_response.CreateOntologyResponse",
        ) -> dict[str, Any]:
            import capo_context.types.create_ontology_response

            return capo_context.types.create_ontology_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateOntology",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_context.types.create_ontology_request.CreateOntologyRequest = {
            "name": name,
            "source_format": source_format,
            "source": source,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.delete_agent_context_response.DeleteAgentContextResponse":
        """<p>Deletes an agent context. Deletion is asynchronous. An agent context that does not exist or is already being deleted returns ResourceNotFoundException.</p>

        Args:
            agent_context_id (str): <p>The agent context to delete, by its ID or ARN.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an agent context
            The following example deletes the agent context ac-8d2b6f1e4a9c4e37b5d0a2c8f6e1b394; deletion is asynchronous, and the agent context no longer appears in GetAgentContext or ListAgentContexts as soon as deletion starts.

            >>> await client.delete_agent_context(agent_context_id='ac-8d2b6f1e4a9c4e37b5d0a2c8f6e1b394')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_agent_context_request.DeleteAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_agent_context_response.DeleteAgentContextResponse"
        ]:
            import capo_context._operations.context.delete_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_agent_context.async_delete_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAgentContext")
        )
        input_: capo_context.types.delete_agent_context_request.DeleteAgentContextRequest = {
            "agent_context_id": agent_context_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_connection(
        self,
        *,
        connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        deletion_mode: Optional["capo_context.types.deletion_mode.DeletionMode"] = None,
    ) -> "capo_context.types.delete_connection_response.DeleteConnectionResponse":
        """<p>Deletes a connection. While any agent context still uses the connection, the request fails with <code>ConflictException</code>. Remove the connection from each agent context with UpdateAgentContext, and wait until AWS Context has removed the connection's data from the agent context, before you retry. For a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> connection, <code>deletionMode</code> specifies whether AWS Context also deletes the AWS Glue connection. If the connection stays <code>DELETING</code>, call DeleteConnection again to finish the cleanup. Deleting a connection that doesn't exist or is already being deleted succeeds, so you can safely retry.</p>

        Args:
            connection_id (str): <p>The connection to delete, by its ID (which starts with <code>conn-</code>) or its ARN.</p>
            deletion_mode (capo_context.types.deletion_mode.DeletionMode, optional): <p>Specifies what happens to the connectivity resources behind the connection: the AWS Glue connection, whether AWS Context created it or you specified an existing one. AWS Context keeps the AWS Glue connections named in <code>glueConnectionMappings</code>. This member doesn't affect agent context content. To remove the connection's content from an agent context, remove the connection from the agent context with UpdateAgentContext. AWS Context never changes your source data. If you omit it, the default is <code>RETAIN</code>. It has no effect on <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a connection
            The following example deletes the connection conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b, which no agent context uses.

            >>> await client.delete_connection(connection_id='conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_connection_request.DeleteConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_connection_response.DeleteConnectionResponse"
        ]:
            import capo_context._operations.context.delete_connection

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_connection.async_delete_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteConnection")
        )
        input_: capo_context.types.delete_connection_request.DeleteConnectionRequest = {
            "connection_id": connection_id
        }
        if deletion_mode is not None:
            input_["deletion_mode"] = deletion_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_curation_policy(
        self,
        *,
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.delete_curation_policy_response.DeleteCurationPolicyResponse":
        """<p>Deletes a curation policy. While the policy is associated with any agent context, the request fails with <code>ConflictException</code>. Disassociate it with DisassociateCurationPolicy first. You can't delete a default policy that AWS Context created in your account: the request fails with <code>ConflictException</code>. Disassociate it instead. After the delete, GetCurationPolicy returns the policy with status <code>DELETED</code>, and ListCurationPolicies doesn't return it. Deleting a policy that is already deleted succeeds.</p>

        Args:
            curation_policy_id (str): <p>The ID of the curation policy to delete.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a curation policy
            The following example deletes a curation policy that isn't associated with any agent context.

            >>> await client.delete_curation_policy(curation_policy_id='pol-9b2d4f6a8c0e4b1d3f5a7c9e1b3d5f7a')
            Delete a curation policy that is still associated with an agent context, which fails with ConflictException
            The following example fails because the curation policy is still associated with an agent context; disassociate it with DisassociateCurationPolicy first.

            >>> await client.delete_curation_policy(curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_curation_policy_request.DeleteCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_curation_policy_response.DeleteCurationPolicyResponse"
        ]:
            import capo_context._operations.context.delete_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_curation_policy.async_delete_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteCurationPolicy")
        )
        input_: capo_context.types.delete_curation_policy_request.DeleteCurationPolicyRequest = {
            "curation_policy_id": curation_policy_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_ontology(
        self,
        *,
        ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.delete_ontology_response.DeleteOntologyResponse":
        """<p>Deletes an ontology that you own and all of its versions. You can't delete an AWS managed ontology. While an agent context maps the ontology, the request fails with <code>ConflictException</code>. Remove the ontology from the agent context's connection mappings with UpdateAgentContext first. If an agent context mapped the ontology in the last 5 minutes, the request also fails with <code>ConflictException</code>, and you can retry later. A <code>DRAFT</code> ontology that an induction created is deleted together with its induction. Deleting an ontology that is already deleted succeeds. AWS Context never reuses the ID of a deleted ontology.</p>

        Args:
            ontology_id (str): <p>The ontology to delete, by its ID or ARN. ListOntologies and GetOntology return its ARN.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an ontology
            The following example deletes an ontology and all of its versions.

            >>> await client.delete_ontology(ontology_id='ont-7d3e9a1c5b2f4e8a9c0d1e2f3a4b5c6d')
            Delete an ontology that an agent context maps, which fails with ConflictException
            The following example fails with ConflictException because an agent context still maps the ontology; remove the ontology from the agent context's connection mappings with UpdateAgentContext, then retry.

            >>> await client.delete_ontology(ontology_id='ont-7d3e9a1c5b2f4e8a9c0d1e2f3a4b5c6d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_ontology_request.DeleteOntologyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_ontology_response.DeleteOntologyResponse"
        ]:
            import capo_context._operations.context.delete_ontology

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_ontology.async_delete_ontology(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOntology")
        )
        input_: capo_context.types.delete_ontology_request.DeleteOntologyRequest = {
            "ontology_id": ontology_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_ontology_induction(
        self,
        *,
        ontology_induction_id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.delete_ontology_induction_response.DeleteOntologyInductionResponse":
        """<p>Deletes an ontology induction. You can delete a <code>FAILED</code> or <code>CANCELLED</code> induction, or one whose ontology is <code>PUBLISHED</code> or was deleted after it was published. While the induction is <code>INDUCING</code>, or while its ontology is still a <code>DRAFT</code>, the request fails with <code>ConflictException</code>. To stop a running induction, call CancelOntologyInduction first. To delete a draft ontology and its induction together, call DeleteOntology. Deleting an induction doesn't change its published ontology.</p>

        Args:
            ontology_induction_id (str): <p>The ID or Amazon Resource Name (ARN) of the ontology induction to delete.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an ontology induction
            The following example deletes a CANCELLED ontology induction.

            >>> await client.delete_ontology_induction(ontology_induction_id='oi-9e8d7c6b5a4f4e3d8c2b1a0f9e8d7c6b')
            Delete an ontology induction whose ontology is a draft, which fails with ConflictException
            The following example fails with ConflictException because the induction's ontology is still a DRAFT; to delete the draft ontology and its induction together, call DeleteOntology.

            >>> await client.delete_ontology_induction(ontology_induction_id='oi-4f2a9c7e1b3d4e6f8a0b2c4d6e8f0a1b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_ontology_induction_request.DeleteOntologyInductionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_ontology_induction_response.DeleteOntologyInductionResponse"
        ]:
            import capo_context._operations.context.delete_ontology_induction

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_ontology_induction.async_delete_ontology_induction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteOntologyInduction")
        )
        input_: capo_context.types.delete_ontology_induction_request.DeleteOntologyInductionRequest = {
            "ontology_induction_id": ontology_induction_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_resource_policy(
        self,
        *,
        resource_arn: "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        expected_revision_id: Optional[
            "capo_context.types.revision_id.RevisionId"
        ] = None,
    ) -> "capo_context.types.delete_resource_policy_response.DeleteResourcePolicyResponse":
        """<p>Removes the resource-based policy from an agent context.</p>

        Args:
            resource_arn (str): <p>ARN of the agent context.</p>
            expected_revision_id (str, optional): <p>The revision that you last read. The delete succeeds only if it matches the stored revision.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove the resource-based policy from an agent context
            The following example removes the resource-based policy from an agent context, only if the stored policy is still at the given revision.

            >>> await client.delete_resource_policy(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', expected_revision_id='9a4f2c6e-1d8b-4b3a-a7e5-0c2d6f8b1e49')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.delete_resource_policy_request.DeleteResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.delete_resource_policy_response.DeleteResourcePolicyResponse"
        ]:
            import capo_context._operations.context.delete_resource_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.delete_resource_policy.async_delete_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteResourcePolicy")
        )
        input_: capo_context.types.delete_resource_policy_request.DeleteResourcePolicyRequest = {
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

    async def disassociate_curation_policy(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.disassociate_curation_policy_response.DisassociateCurationPolicyResponse":
        """<p>Disassociates a curation policy from an agent context, so the agent context stops enforcing it.</p>

        Args:
            agent_context_id (str): <p>The agent context to unlink the policy from, by its ID or ARN.</p>
            curation_policy_id (str): <p>The ID of the curation policy to disassociate from the agent context.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Disassociate a curation policy from an agent context
            The following example disassociates a curation policy from an agent context, so the agent context stops enforcing it.

            >>> await client.disassociate_curation_policy(agent_context_id='ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d', curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.disassociate_curation_policy_request.DisassociateCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.disassociate_curation_policy_response.DisassociateCurationPolicyResponse"
        ]:
            import capo_context._operations.context.disassociate_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.disassociate_curation_policy.async_disassociate_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisassociateCurationPolicy")
        )
        input_: capo_context.types.disassociate_curation_policy_request.DisassociateCurationPolicyRequest = {
            "agent_context_id": agent_context_id,
            "curation_policy_id": curation_policy_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def execute_sql(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier",
        query: "capo_context.types.sql_data_query.SqlDataQuery",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.execute_sql_response.ExecuteSqlResponse":
        """<p>Runs one read-only SQL query over the tables of a connection in an agent context, and returns the result as typed columns and rows. Use this to read structured data directly when you can write the query yourself. If the result's rows are larger than 5 MiB, the call fails with <code>ValidationException</code>. Add a <code>LIMIT</code> clause or select fewer columns.</p>

        Args:
            agent_context_id (str): <p>The agent context that owns the connection, by ID or full ARN.</p>
            connection_id (str): <p>The connection to run against. Must be a GLUE_DATA_CATALOG connection linked to the agent context. Its access configuration (<code>accessConfig</code>) determines how AWS Context reads the tables.</p>
            query (capo_context.types.sql_data_query.SqlDataQuery): <p>The query to run: a SQL statement and the AWS Glue tables that it reads. For the SQL rules and limits, see <code>SqlQuery</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Run a SQL query
            The following example totals order value by sales region from an AWS Glue table that a connection in the agent context links, and returns the top three sales regions.

            >>> await client.execute_sql(agent_context_id='ac-0123456789abcdef0123456789abcdef', connection_id='conn-0123456789abcdef0123456789abcdef', query={'sql': {'statement': 'SELECT "sales_region", SUM("order_total") AS "total_sales" FROM "arn:aws:glue:us-east-1:111122223333:table/sales_analytics/orders" GROUP BY "sales_region" ORDER BY "total_sales" DESC LIMIT 3', 'tables': [{'glueTableArn': 'arn:aws:glue:us-east-1:111122223333:table/sales_analytics/orders'}]}})
            Run a SQL query on a connection that isn't linked, which fails with ResourceNotFoundException
            The following example fails with ResourceNotFoundException because the connection isn't linked to the agent context.

            >>> await client.execute_sql(agent_context_id='ac-0123456789abcdef0123456789abcdef', connection_id='conn-fedcba9876543210fedcba9876543210', query={'sql': {'statement': 'SELECT "order_id" FROM "arn:aws:glue:us-east-1:111122223333:table/sales_analytics/orders" LIMIT 10', 'tables': [{'glueTableArn': 'arn:aws:glue:us-east-1:111122223333:table/sales_analytics/orders'}]}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.execute_sql_request.ExecuteSqlRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.execute_sql_response.ExecuteSqlResponse"
        ]:
            import capo_context._operations.context.execute_sql

            (
                output,
                http_response,
            ) = await capo_context._operations.context.execute_sql.async_execute_sql(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.execute_sql_request.ExecuteSqlRequest",
        ) -> dict[str, Any]:
            import capo_context.types.execute_sql_request

            return capo_context.types.execute_sql_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_context.types.execute_sql_response.ExecuteSqlResponse",
        ) -> dict[str, Any]:
            import capo_context.types.execute_sql_response

            return capo_context.types.execute_sql_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ExecuteSql", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_context.types.execute_sql_request.ExecuteSqlRequest = {
            "agent_context_id": agent_context_id,
            "connection_id": connection_id,
            "query": query,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_agent_context_response.GetAgentContextResponse":
        """<p>Returns an agent context's configuration and status.</p>

        Args:
            agent_context_id (str): <p>The agent context to return, by its ID or ARN.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an agent context
            The following example returns the configuration and status of the agent context ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53.

            >>> await client.get_agent_context(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_agent_context_request.GetAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_agent_context_response.GetAgentContextResponse"
        ]:
            import capo_context._operations.context.get_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_agent_context.async_get_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAgentContext")
        )
        input_: capo_context.types.get_agent_context_request.GetAgentContextRequest = {
            "agent_context_id": agent_context_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_change_set(
        self,
        *,
        change_set_id: "capo_context.types.change_set_id.ChangeSetId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_change_set_response.GetChangeSetResponse":
        """<p>Returns one change set's metadata: its <code>status</code> and the other fields of the change set, without its operations. To see what the change set wrote, list its operations with ListChangeSetOperations. For <code>changeSetId</code>, pass a change set's <code>id</code> from ListChangeSets.</p>

        Args:
            change_set_id (str): <p>The change set to fetch, by its opaque instance ID.</p>
            agent_context_id (str): <p>The agent context that owns the change set, by its ID or ARN.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a change set
            The following example returns the metadata of a change set that ontology grounding produced and that a curation policy holds for review, including the changeSetVersion to pass to UpdateChangeSet.

            >>> await client.get_change_set(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', change_set_id='cs-6d8f0b2c4e1a4c7d9f3b5e7a9c1d3f5b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_change_set_request.GetChangeSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_change_set_response.GetChangeSetResponse"
        ]:
            import capo_context._operations.context.get_change_set

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_change_set.async_get_change_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetChangeSet")
        )
        input_: capo_context.types.get_change_set_request.GetChangeSetRequest = {
            "change_set_id": change_set_id,
            "agent_context_id": agent_context_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_connection(
        self,
        *,
        connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_connection_response.GetConnectionResponse":
        """<p>Returns a connection's configuration and status.</p>

        Args:
            connection_id (str): <p>The connection to return, by its ID (which starts with <code>conn-</code>) or its ARN.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a connection
            The following example returns the configuration and status of the connection conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b.

            >>> await client.get_connection(connection_id='conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_connection_request.GetConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_connection_response.GetConnectionResponse"
        ]:
            import capo_context._operations.context.get_connection

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_connection.async_get_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetConnection")
        )
        input_: capo_context.types.get_connection_request.GetConnectionRequest = {
            "connection_id": connection_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_curation_policy(
        self,
        *,
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        version: Optional[
            "capo_context.types.curation_policy_version.CurationPolicyVersion"
        ] = None,
    ) -> "capo_context.types.get_curation_policy_response.GetCurationPolicyResponse":
        """<p>Returns a curation policy's configuration, status, and policy document.</p>

        Args:
            curation_policy_id (str): <p>The ID of the curation policy to return.</p>
            version (str, optional): <p>The version to return: <code>DRAFT</code> for the working copy, or a published version number. If you omit it, AWS Context returns the working copy.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a published version of a curation policy
            The following example returns version 1 of a curation policy, including the Cedar policy document that the associated agent contexts enforce.

            >>> await client.get_curation_policy(curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e', version='1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_curation_policy_request.GetCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_curation_policy_response.GetCurationPolicyResponse"
        ]:
            import capo_context._operations.context.get_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_curation_policy.async_get_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCurationPolicy")
        )
        input_: capo_context.types.get_curation_policy_request.GetCurationPolicyRequest = {
            "curation_policy_id": curation_policy_id
        }
        if version is not None:
            input_["version"] = version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_curation_proposal(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        curation_proposal_id: "capo_context.types.curation_proposal_id.CurationProposalId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> (
        "capo_context.types.get_curation_proposal_response.GetCurationProposalResponse"
    ):
        """<p>Returns a curation proposal and a summary of the change that it holds for review. ListChangeSetOperations returns the change's individual operations.</p>

        Args:
            agent_context_id (str): <p>The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>
            curation_proposal_id (str): <p>The proposal to fetch, by its opaque instance ID.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a curation proposal
            The following example returns a curation proposal that a curation policy held for review, including the revisionId to pass when you accept or reject it.

            >>> await client.get_curation_proposal(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', curation_proposal_id='cp-dc0af01d4ca5847e27d63a3e30a0c9c6')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_curation_proposal_request.GetCurationProposalRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_curation_proposal_response.GetCurationProposalResponse"
        ]:
            import capo_context._operations.context.get_curation_proposal

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_curation_proposal.async_get_curation_proposal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetCurationProposal")
        )
        input_: capo_context.types.get_curation_proposal_request.GetCurationProposalRequest = {
            "agent_context_id": agent_context_id,
            "curation_proposal_id": curation_proposal_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_ontology(
        self,
        *,
        ontology_id: "capo_context.types.ontology_identifier.OntologyIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        version: Optional[
            "capo_context.types.ontology_version_string.OntologyVersionString"
        ] = None,
        source_format: Optional[
            "capo_context.types.ontology_source_format.OntologySourceFormat"
        ] = None,
    ) -> "capo_context.types.get_ontology_response.GetOntologyResponse":
        """<p>Returns an ontology's status and one of its versions.</p>

        Args:
            ontology_id (str): <p>The ontology to return, by its ID or ARN (see <code>OntologyIdentifier</code>).</p>
            version (str, optional): <p>The version to return, in MAJOR.MINOR.PATCH form, for example <code>1.0.0</code>. If you omit it, GetOntology returns the current default version.</p>
            source_format (capo_context.types.ontology_source_format.OntologySourceFormat, optional): <p>Return the version's source document in <code>source</code>, in this format, in place of the template. The response then has no <code>template</code>. The format must be the version's <code>sourceFormat</code>. On a <code>DRAFT</code> ontology, GetOntology returns the draft, with or without <code>version</code> (its only version is 1.0.0). If the ontology is AWS managed, whose source is never returned, or the version has no source document, the request fails with <code>ValidationException</code>. If you omit it, the response has the template and no source.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an ontology and its source document
            The following example returns the current default version of an ontology, with its Turtle source document in place of the template.

            >>> await client.get_ontology(ontology_id='ont-7d3e9a1c5b2f4e8a9c0d1e2f3a4b5c6d', source_format='TURTLE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_ontology_request.GetOntologyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_ontology_response.GetOntologyResponse"
        ]:
            import capo_context._operations.context.get_ontology

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_ontology.async_get_ontology(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.get_ontology_response.GetOntologyResponse",
        ) -> dict[str, Any]:
            import capo_context.types.get_ontology_response

            return capo_context.types.get_ontology_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetOntology", redact_output=_redact_output),
        )
        input_: capo_context.types.get_ontology_request.GetOntologyRequest = {
            "ontology_id": ontology_id
        }
        if version is not None:
            input_["version"] = version
        if source_format is not None:
            input_["source_format"] = source_format

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_ontology_induction(
        self,
        *,
        ontology_induction_id: "capo_context.types.ontology_induction_identifier.OntologyInductionIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_ontology_induction_response.GetOntologyInductionResponse":
        """<p>Returns an ontology induction's status, and, once it is a draft, the ontology it created.</p>

        Args:
            ontology_induction_id (str): <p>The ID or Amazon Resource Name (ARN) of the ontology induction to return.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an ontology induction
            The following example returns an ontology induction that has finished and created a DRAFT ontology.

            >>> await client.get_ontology_induction(ontology_induction_id='oi-4f2a9c7e1b3d4e6f8a0b2c4d6e8f0a1b')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_ontology_induction_request.GetOntologyInductionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_ontology_induction_response.GetOntologyInductionResponse"
        ]:
            import capo_context._operations.context.get_ontology_induction

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_ontology_induction.async_get_ontology_induction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.get_ontology_induction_response.GetOntologyInductionResponse",
        ) -> dict[str, Any]:
            import capo_context.types.get_ontology_induction_response

            return capo_context.types.get_ontology_induction_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetOntologyInduction", redact_output=_redact_output),
        )
        input_: capo_context.types.get_ontology_induction_request.GetOntologyInductionRequest = {
            "ontology_induction_id": ontology_induction_id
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
        *,
        resource_arn: "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_resource_policy_response.GetResourcePolicyResponse":
        """<p>Returns the resource-based policy attached to an agent context, with its revision ID.</p>

        Args:
            resource_arn (str): <p>ARN of the agent context.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the resource-based policy of an agent context
            The following example returns the resource-based policy attached to an agent context, with the revision ID to pass to PutResourcePolicy or DeleteResourcePolicy.

            >>> await client.get_resource_policy(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53')
            Get the policy of an agent context that has none, which fails with ResourceNotFoundException
            The following example shows the ResourceNotFoundException returned when no resource-based policy is attached to the agent context.

            >>> await client.get_resource_policy(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-8d2b6f1e4a9c4e37b5d0a2c8f6e1b394')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_resource_policy_request.GetResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_resource_policy_response.GetResourcePolicyResponse"
        ]:
            import capo_context._operations.context.get_resource_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_resource_policy.async_get_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourcePolicy")
        )
        input_: capo_context.types.get_resource_policy_request.GetResourcePolicyRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_task(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        task_id: "capo_context.types.task_id.TaskId",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.get_task_response.GetTaskResponse":
        """<p>Returns a task's configuration, status, and results.</p>

        Args:
            agent_context_id (str): <p>The agent context, as an ID or ARN.</p>
            task_id (str): <p>The ID of the task to return.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a completed task
            The following example gets a data dictionary import task that has completed and lists the change sets that it created.

            >>> await client.get_task(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', task_id='task-6e2b9f1c4a7d4e38b5c0a9f2d7e1b364')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.get_task_request.GetTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.get_task_response.GetTaskResponse"
        ]:
            import capo_context._operations.context.get_task

            (
                output,
                http_response,
            ) = await capo_context._operations.context.get_task.async_get_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.get_task_response.GetTaskResponse",
        ) -> dict[str, Any]:
            import capo_context.types.get_task_response

            return capo_context.types.get_task_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTask", redact_output=_redact_output)
        )
        input_: capo_context.types.get_task_request.GetTaskRequest = {
            "agent_context_id": agent_context_id,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_agent_contexts(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_agent_contexts_response.ListAgentContextsResponse":
        """<p>Lists the agent contexts in your account. A page can hold fewer items than <code>maxResults</code>, or none, and still return a <code>nextToken</code>. Keep paging until <code>nextToken</code> is absent.</p>

        Args:
            max_results (int, optional): <p>Maximum number of results per page (upper bound, not a target). Defaults to 50 when absent. The service might return fewer items.</p>
            next_token (str, optional): <p>Opaque pagination cursor from a prior response. Omit for the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List agent contexts
            The following example lists the agent contexts in the account.

            >>> await client.list_agent_contexts(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_agent_contexts_request.ListAgentContextsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_agent_contexts_response.ListAgentContextsResponse"
        ]:
            import capo_context._operations.context.list_agent_contexts

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_agent_contexts.async_list_agent_contexts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAgentContexts")
        )
        input_: capo_context.types.list_agent_contexts_request.ListAgentContextsRequest = {}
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

    async def iter_list_agent_contexts(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.agent_context_summary.AgentContextSummary]":
        _token = next_token
        while True:
            _response = await self.list_agent_contexts(
                config_overrides=config_overrides,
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

    async def list_change_set_operations(
        self,
        *,
        change_set_id: "capo_context.types.change_set_id.ChangeSetId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_change_set_operations_response.ListChangeSetOperationsResponse":
        """<p>Returns what one change set wrote: every operation it holds (the nodes and relationships it adds, updates, or deletes), one page at a time, in order. This is the only read that returns a change set's contents.</p>

        Args:
            change_set_id (str): <p>The change set whose operations to page through, by its opaque instance ID.</p>
            agent_context_id (str): <p>The agent context that owns the change set, as an ID or ARN. Authorization is on this agent context's ARN, and a change set of another agent context is a ResourceNotFoundException.</p>
            max_results (int, optional): <p>Maximum number of operations per page (upper bound, not a target). Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>
            next_token (str, optional): <p>The pagination token from a previous response. Omit it for the first page.</p> <p>The request fails with <code>ValidationException</code>, and you must start again without a token, in these cases:</p> <ul> <li> <p>The token was issued before an <code>UpdateChangeSet</code> edit, and the change set is still <code>PENDING</code>.</p> </li> <li> <p>The token was issued while an edited change set was <code>PENDING</code>, and the change set's status has since changed.</p> </li> <li> <p>The token was issued to another end user or for another change set.</p> </li> </ul> <p>On an <code>ACL_RESTRICTED</code> change set, AWS Context checks access before it reads the token, so a caller without access gets <code>AccessDeniedException</code> whatever token it sends. For an allowed end user, the token also carries the access decision, which expires after a few minutes. AWS Context then checks access again before it returns the page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the operations in a change set
            The following example returns the operations in a change set that ontology grounding produced for one table: a link from the table to an ontology class, and a link from each of two columns to an ontology property.

            >>> await client.list_change_set_operations(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', change_set_id='cs-6d8f0b2c4e1a4c7d9f3b5e7a9c1d3f5b', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_change_set_operations_request.ListChangeSetOperationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_change_set_operations_response.ListChangeSetOperationsResponse"
        ]:
            import capo_context._operations.context.list_change_set_operations

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_change_set_operations.async_list_change_set_operations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.list_change_set_operations_response.ListChangeSetOperationsResponse",
        ) -> dict[str, Any]:
            import capo_context.types.list_change_set_operations_response

            return capo_context.types.list_change_set_operations_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListChangeSetOperations", redact_output=_redact_output),
        )
        input_: capo_context.types.list_change_set_operations_request.ListChangeSetOperationsRequest = {
            "change_set_id": change_set_id,
            "agent_context_id": agent_context_id,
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

    async def iter_list_change_set_operations(
        self,
        *,
        change_set_id: "capo_context.types.change_set_id.ChangeSetId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.change_set_operation.ChangeSetOperation]":
        _token = next_token
        while True:
            _response = await self.list_change_set_operations(
                config_overrides=config_overrides,
                change_set_id=change_set_id,
                agent_context_id=agent_context_id,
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

    async def list_change_sets(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        status: "capo_context.types.change_set_status.ChangeSetStatus",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        access_control: Optional[
            "capo_context.types.access_control.AccessControl"
        ] = None,
        generated_by: Optional["capo_context.types.activity.Activity"] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_change_sets_response.ListChangeSetsResponse":
        """<p>Lists an agent context's change sets that have the specified <code>status</code>, newest first. Each item is a summary of the change set, without its operations. To see what a change set wrote, call ListChangeSetOperations with its <code>id</code> as <code>changeSetId</code>.</p>

        Args:
            agent_context_id (str): <p>The agent context whose change sets you want to list, by its ID or ARN.</p>
            status (capo_context.types.change_set_status.ChangeSetStatus): <p>The status of the change sets to list, for example <code>PUBLISHED</code>. Required. A request lists one status, so to list several statuses, make one request for each. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p>
            access_control (capo_context.types.access_control.AccessControl, optional): <p>The <code>accessControl</code> value to list change sets for. If you omit it, every change set in the status is listed, each with its <code>accessControl</code>. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>
            generated_by (capo_context.types.activity.Activity, optional): <p>The activity that generated the change sets to list, for example <code>ENTITY_RESOLUTION</code>. If you omit it, change sets from every activity are listed. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>. A change set without a <code>generatedBy</code>, for example one that AWS Context wrote when it loaded an ontology's schema, matches no value.</p> <p>Valid values:</p> <ul> <li> <p> <code>DATA_SOURCE_EXTRACTION</code> - AWS Context extracted the content from a connected data source with a model, for example from the documents of an Amazon Bedrock knowledge base.</p> </li> <li> <p> <code>DATA_SOURCE_INGESTION</code> - AWS Context ingested content from a connected data source as a repeatable projection of the source, such as an AWS Glue Data Catalog sync.</p> </li> <li> <p> <code>ENTITY_RESOLUTION</code> - AWS Context merged duplicate entities into one canonical entity.</p> </li> <li> <p> <code>ONTOLOGY_GROUNDING</code> - AWS Context linked an ontology class to the data entities that instantiate it.</p> </li> <li> <p> <code>TRACE_ANALYSIS</code> - AWS Context derived skills and instructions from recorded agent sessions.</p> </li> <li> <p> <code>IMPORT_DATA_DICTIONARY_TASK</code> - An <code>IMPORT_DATA_DICTIONARY</code> task wrote the content. Change sets from earlier <code>IMPORT_VERIFIED_QUERIES</code> tasks can also carry this value.</p> </li> <li> <p> <code>IMPORT_VERIFIED_QUERIES_TASK</code> - An <code>IMPORT_VERIFIED_QUERIES</code> task wrote the content.</p> </li> <li> <p> <code>IMPORT_ONTOLOGY_TASK</code> - An <code>IMPORT_ONTOLOGY</code> task imported an ontology.</p> </li> <li> <p> <code>DIRECT_MODIFICATION</code> - A person, an agent, or an application called <code>CreateChangeSet</code> directly.</p> </li> </ul>
            max_results (int, optional): <p>Maximum number of results per page (upper bound, not a target). The service might return fewer.</p>
            next_token (str, optional): <p>Opaque pagination cursor from a prior response. Omit for the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List published change sets
            The following example lists an agent context's published change sets, newest first, two per page.

            >>> await client.list_change_sets(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', status='PUBLISHED', max_results=2)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_change_sets_request.ListChangeSetsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_change_sets_response.ListChangeSetsResponse"
        ]:
            import capo_context._operations.context.list_change_sets

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_change_sets.async_list_change_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListChangeSets")
        )
        input_: capo_context.types.list_change_sets_request.ListChangeSetsRequest = {
            "agent_context_id": agent_context_id,
            "status": status,
        }
        if access_control is not None:
            input_["access_control"] = access_control
        if generated_by is not None:
            input_["generated_by"] = generated_by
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

    async def iter_list_change_sets(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        status: "capo_context.types.change_set_status.ChangeSetStatus",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        access_control: Optional[
            "capo_context.types.access_control.AccessControl"
        ] = None,
        generated_by: Optional["capo_context.types.activity.Activity"] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.change_set_summary.ChangeSetSummary]":
        _token = next_token
        while True:
            _response = await self.list_change_sets(
                config_overrides=config_overrides,
                agent_context_id=agent_context_id,
                status=status,
                access_control=access_control,
                generated_by=generated_by,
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

    async def list_connections(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_connections_response.ListConnectionsResponse":
        """<p>Lists the connections in your account, most recently updated first.</p>

        Args:
            max_results (int, optional): <p>Maximum number of results per page (upper bound, not a target). Defaults to 50 when absent. The service might return fewer items.</p>
            next_token (str, optional): <p>Opaque pagination cursor from a prior response. Omit for the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List connections
            The following example lists the connections in the account, most recently updated first.

            >>> await client.list_connections(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_connections_request.ListConnectionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_connections_response.ListConnectionsResponse"
        ]:
            import capo_context._operations.context.list_connections

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_connections.async_list_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListConnections")
        )
        input_: capo_context.types.list_connections_request.ListConnectionsRequest = {}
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

    async def iter_list_connections(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.connection_summary.ConnectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_connections(
                config_overrides=config_overrides,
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

    async def list_curation_policies(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        agent_context_id: Optional[
            "capo_context.types.agent_context_identifier.AgentContextIdentifier"
        ] = None,
        status: Optional[
            "capo_context.types.curation_policy_status_filter.CurationPolicyStatusFilter"
        ] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_curation_policies_response.ListCurationPoliciesResponse":
        """<p>Lists the curation policies in your account, or the ones associated with an agent context. Each item is a summary without the policy document. GetCurationPolicy returns the document. If <code>agentContextId</code> doesn't name an agent context in your account, the operation returns an empty page instead of an error.</p>

        Args:
            agent_context_id (str, optional): <p>The agent context whose associated policies you want to list, by its ID or ARN. If you omit it, every policy in your account is listed.</p>
            status (capo_context.types.curation_policy_status_filter.CurationPolicyStatusFilter, optional): <p>Return only policies with this status. If you omit it, policies in both statuses are returned.</p> <p>Valid values:</p> <ul> <li> <p> <code>DRAFT</code> - Policies that have never been published.</p> </li> <li> <p> <code>ACTIVE</code> - Policies with a published version.</p> </li> </ul>
            max_results (int, optional): <p>Maximum number of results per page (upper bound, not a target). The service might return fewer. Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>
            next_token (str, optional): <p>Opaque pagination cursor from a prior response. Omit for the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the curation policies in your account
            The following example lists the curation policies in the account, one published and one still a draft.

            >>> await client.list_curation_policies(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_curation_policies_request.ListCurationPoliciesRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_curation_policies_response.ListCurationPoliciesResponse"
        ]:
            import capo_context._operations.context.list_curation_policies

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_curation_policies.async_list_curation_policies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCurationPolicies")
        )
        input_: capo_context.types.list_curation_policies_request.ListCurationPoliciesRequest = {}
        if agent_context_id is not None:
            input_["agent_context_id"] = agent_context_id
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

    async def iter_list_curation_policies(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        agent_context_id: Optional[
            "capo_context.types.agent_context_identifier.AgentContextIdentifier"
        ] = None,
        status: Optional[
            "capo_context.types.curation_policy_status_filter.CurationPolicyStatusFilter"
        ] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.curation_policy_summary.CurationPolicySummary]":
        _token = next_token
        while True:
            _response = await self.list_curation_policies(
                config_overrides=config_overrides,
                agent_context_id=agent_context_id,
                status=status,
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

    async def list_curation_proposals(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        status: "capo_context.types.curation_proposal_status.CurationProposalStatus",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        access_control: Optional[
            "capo_context.types.access_control.AccessControl"
        ] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_curation_proposals_response.ListCurationProposalsResponse":
        """<p>Lists an agent context's curation proposals, newest first. A curation proposal holds a change to the agent context for review.</p>

        Args:
            agent_context_id (str): <p>The agent context whose proposals you want to list, by its ID or ARN.</p>
            status (capo_context.types.curation_proposal_status.CurationProposalStatus): <p>The status to scope the queue to, for example, PENDING_REVIEW for the review queue. Required: a request lists one status, so list each status you want in its own request.</p> <p>Valid values:</p> <ul> <li> <p> <code>PENDING_REVIEW</code> - Waiting for a curator's decision. The only status Accept and Reject act on.</p> </li> <li> <p> <code>APPROVED</code> - A curator accepted it. Its change set is published or publishing.</p> </li> <li> <p> <code>REJECTED</code> - Closed without applying its change set: a curator rejected it, or the service did when a holding policy's review window passed with no decision (<code>statusReasonCode</code> REQUEST_EXPIRED).</p> </li> <li> <p> <code>SUPERSEDED</code> - A newer proposal for the same document replaced it.</p> </li> <li> <p> <code>FAILED</code> - The proposal was accepted, but publishing its change set failed. This status is final. To apply the change, submit it again.</p> </li> <li> <p> <code>PUBLISHING</code> - Accepted and publishing asynchronously (an ontology-schema publish). The status then changes to APPROVED or FAILED.</p> </li> <li> <p> <code>ARCHIVED</code> - The connection that produced it was removed from the agent context. <code>statusReason.code</code> is CONNECTION_REMOVED.</p> </li> </ul>
            access_control (capo_context.types.access_control.AccessControl, optional): <p>The <code>accessControl</code> value to list proposals for. If you omit it, every proposal in the status is listed, each with its <code>accessControl</code>. If you specify a value that isn't listed, the request fails with <code>ValidationException</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>ACL_RESTRICTED</code> - Only an allowed end user can read the content (its operations), and the change set can't be edited. Every caller can read its metadata, and its proposal's <code>title</code> names no nodes or edges.</p> </li> <li> <p> <code>NO_ACL</code> - Every caller can read the content.</p> </li> </ul>
            max_results (int, optional): <p>Maximum number of results per page (upper bound, not a target). The service might return fewer. Defaults to 50. A value outside 1–100 fails with <code>ValidationException</code>.</p>
            next_token (str, optional): <p>Opaque pagination cursor from a prior response. Omit for the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the curation proposals waiting for review
            The following example lists the curation proposals of an agent context that are waiting for a curator's decision, newest first.

            >>> await client.list_curation_proposals(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', status='PENDING_REVIEW', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_curation_proposals_request.ListCurationProposalsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_curation_proposals_response.ListCurationProposalsResponse"
        ]:
            import capo_context._operations.context.list_curation_proposals

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_curation_proposals.async_list_curation_proposals(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListCurationProposals")
        )
        input_: capo_context.types.list_curation_proposals_request.ListCurationProposalsRequest = {
            "agent_context_id": agent_context_id,
            "status": status,
        }
        if access_control is not None:
            input_["access_control"] = access_control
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

    async def iter_list_curation_proposals(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        status: "capo_context.types.curation_proposal_status.CurationProposalStatus",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        access_control: Optional[
            "capo_context.types.access_control.AccessControl"
        ] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.curation_proposal_summary.CurationProposalSummary]":
        _token = next_token
        while True:
            _response = await self.list_curation_proposals(
                config_overrides=config_overrides,
                agent_context_id=agent_context_id,
                status=status,
                access_control=access_control,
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

    async def list_ontologies(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_ontologies_response.ListOntologiesResponse":
        """<p>Lists the ontologies in your account, with the status of each.</p>

        Args:
            max_results (int, optional): <p>The maximum number of ontology summaries to return in one page, 1–100. Defaults to 50. A value outside this range fails with ValidationException. AWS Context doesn't clamp it.</p>
            next_token (str, optional): <p>Opaque continuation token from a prior response's nextToken. Omit on the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List ontologies
            The following example lists the ontologies in the account: one created with CreateOntology and one created by an ontology induction and then published.

            >>> await client.list_ontologies(max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_ontologies_request.ListOntologiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_ontologies_response.ListOntologiesResponse"
        ]:
            import capo_context._operations.context.list_ontologies

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_ontologies.async_list_ontologies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOntologies")
        )
        input_: capo_context.types.list_ontologies_request.ListOntologiesRequest = {}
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

    async def iter_list_ontologies(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.ontology_summary.OntologySummary]":
        _token = next_token
        while True:
            _response = await self.list_ontologies(
                config_overrides=config_overrides,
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

    async def list_ontology_inductions(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_ontology_inductions_response.ListOntologyInductionsResponse":
        """<p>Lists the ontology inductions in your account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of inductions to return in one page, from 1 to 100. Defaults to 50.</p>
            next_token (str, optional): <p>Opaque continuation token from a prior response's nextToken. Omit on the first page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List ontology inductions
            The following example lists the ontology inductions in the account: one that created a DRAFT ontology and one that was cancelled.

            >>> await client.list_ontology_inductions(max_results=50)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_ontology_inductions_request.ListOntologyInductionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_ontology_inductions_response.ListOntologyInductionsResponse"
        ]:
            import capo_context._operations.context.list_ontology_inductions

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_ontology_inductions.async_list_ontology_inductions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOntologyInductions")
        )
        input_: capo_context.types.list_ontology_inductions_request.ListOntologyInductionsRequest = {}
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

    async def iter_list_ontology_inductions(
        self,
        *,
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.ontology_induction_summary.OntologyInductionSummary]":
        _token = next_token
        while True:
            _response = await self.list_ontology_inductions(
                config_overrides=config_overrides,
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

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_context.types.taggable_resource_arn.TaggableResourceArn",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> (
        "capo_context.types.list_tags_for_resource_response.ListTagsForResourceResponse"
    ):
        """<p>Returns the tags on an agent context, connection, curation policy, customer-owned ontology, or ontology induction.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource whose tags you want to list.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the tags on an agent context
            The following example lists the tags on the agent context ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d.

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_context._operations.context.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_context.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_tasks(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        status: Optional["capo_context.types.task_status.TaskStatus"] = None,
        type: Optional["capo_context.types.task_type.TaskType"] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_context.types.list_tasks_response.ListTasksResponse":
        """<p>Lists an agent context's tasks, newest first.</p>

        Args:
            agent_context_id (str): <p>The agent context, as an ID or ARN.</p>
            status (capo_context.types.task_status.TaskStatus, optional): <p>Specify a status to list only the tasks with that status.</p>
            type (capo_context.types.task_type.TaskType, optional): <p>Specify a type to list only the tasks of that type.</p>
            max_results (int, optional): <p>The maximum number of tasks to return in one page, from 1–100. The service can return fewer. Defaults to 20. A value outside 1–100 fails with <code>ValidationException</code>.</p>
            next_token (str, optional): <p>The pagination token from a previous ListTasks response. Omit it for the first page, and keep the <code>status</code> and <code>type</code> filters the same on every page.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the tasks of an agent context
            The following example lists the tasks of an agent context, newest first.

            >>> await client.list_tasks(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.list_tasks_request.ListTasksRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.list_tasks_response.ListTasksResponse"
        ]:
            import capo_context._operations.context.list_tasks

            (
                output,
                http_response,
            ) = await capo_context._operations.context.list_tasks.async_list_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.list_tasks_response.ListTasksResponse",
        ) -> dict[str, Any]:
            import capo_context.types.list_tasks_response

            return capo_context.types.list_tasks_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTasks", redact_output=_redact_output),
        )
        input_: capo_context.types.list_tasks_request.ListTasksRequest = {
            "agent_context_id": agent_context_id
        }
        if status is not None:
            input_["status"] = status
        if type is not None:
            input_["type"] = type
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

    async def iter_list_tasks(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        status: Optional["capo_context.types.task_status.TaskStatus"] = None,
        type: Optional["capo_context.types.task_type.TaskType"] = None,
        max_results: Optional["capo_context.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_context.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_context.types.task_summary.TaskSummary]":
        _token = next_token
        while True:
            _response = await self.list_tasks(
                config_overrides=config_overrides,
                agent_context_id=agent_context_id,
                status=status,
                type=type,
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
        *,
        resource_arn: "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn",
        policy: "capo_context.types.resource_policy.ResourcePolicy",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        expected_revision_id: Optional[
            "capo_context.types.revision_id.RevisionId"
        ] = None,
    ) -> "capo_context.types.put_resource_policy_response.PutResourcePolicyResponse":
        """<p>Attaches a resource-based policy to an agent context, or replaces the one it has. The policy controls which other accounts can call operations on the agent context. Returns the policy's revision ID.</p>

        Args:
            resource_arn (str): <p>ARN of the agent context to attach the policy to.</p>
            policy (str): <p>The resource-based policy document.</p>
            expected_revision_id (str, optional): <p>The revision that you last read. The write succeeds only if it matches the stored revision.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Attach a resource-based policy to an agent context
            The following example lets account 444455556666 also get an agent context, in addition to searching and traversing it, replacing the policy at the revision that GetResourcePolicy returned.

            >>> await client.put_resource_policy(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', policy='{"Version":"2012-10-17","Statement":[{"Sid":"AllowAnalyticsAccountRead","Effect":"Allow","Principal":{"AWS":"arn:aws:iam::444455556666:root"},"Action":["context:GetAgentContext","context:SearchAgentContext","context:TraverseAgentContext"],"Resource":"arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53"}]}', expected_revision_id='3c7e1a9f-2b4d-4e6a-8f0c-5d9b1e3a7c2f')
            Put a policy with a stale revision ID, which fails with ConflictException
            The following example shows the ConflictException returned when expectedRevisionId doesn't match the stored revision because another writer changed the policy first.

            >>> await client.put_resource_policy(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', policy='{"Version":"2012-10-17","Statement":[{"Sid":"AllowAnalyticsAccountRead","Effect":"Allow","Principal":{"AWS":"arn:aws:iam::444455556666:root"},"Action":["context:SearchAgentContext","context:TraverseAgentContext"],"Resource":"arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53"}]}', expected_revision_id='3c7e1a9f-2b4d-4e6a-8f0c-5d9b1e3a7c2f')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.put_resource_policy_request.PutResourcePolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.put_resource_policy_response.PutResourcePolicyResponse"
        ]:
            import capo_context._operations.context.put_resource_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.put_resource_policy.async_put_resource_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutResourcePolicy")
        )
        input_: capo_context.types.put_resource_policy_request.PutResourcePolicyRequest = {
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

    async def put_trace(
        self,
        *,
        format: "capo_context.types.trace_format.TraceFormat",
        trace_documents: "capo_context.types.trace_document_list.TraceDocumentList",
        agent_context_arns: "capo_context.types.agent_context_only_arn_list.AgentContextOnlyArnList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        session_id: Optional["capo_context.types.session_id.SessionId"] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        trace_metadata: Optional[
            "capo_context.types.trace_metadata.TraceMetadata"
        ] = None,
        access_control_config: Optional[
            "capo_context.types.access_control_config.AccessControlConfig"
        ] = None,
    ) -> "capo_context.types.put_trace_response.PutTraceResponse":
        """<p>Submits an agent's execution traces so that AWS Context can extract reusable knowledge and skills from them. Call it when an agent finishes a task or session that is worth learning from. In <code>agentContextArns</code>, name the agent contexts that the traces are about. AWS Context analyzes the traces for each of them.</p> <p>Each <code>traceDocuments</code> entry is one raw trace document in the trace schema that <code>format</code> selects. You can send 1–100 documents per call. Each document can be up to 5 MiB before encoding. If you use an AWS SDK, pass each document's raw bytes. If you call PutTrace through the agent context's MCP server or another JSON client, send each document as a base64-encoded string. To send a larger trace, split it across calls that share a <code>sessionId</code>.</p> <p> <code>sessionId</code> groups related calls into one session. If you omit it, AWS Context generates one and returns it in the response so that you can reuse it.</p> <p>Each agent context can hold up to 100,000 trace documents. If a request would exceed this quota, it fails with <code>ServiceQuotaExceededException</code>, and AWS Context stores no documents. If a request fails for any other reason, AWS Context might have stored some of its documents. To store the rest without duplicates, retry with the same <code>clientToken</code>.</p>

        Args:
            session_id (str, optional): <p>The agent session this trace belongs to and the grouping key: multiple PutTrace calls with the same <code>sessionId</code> are one session. Optional. If you omit it, the service generates one and returns it in the response. It is not the <code>traceId</code>: an OTLP batch carries many trace_ids under one session.</p>
            client_token (str, optional): <p>Makes the call idempotent. A retry with the same token and the same request returns the same <code>sessionId</code> and does not write the traces again. Reusing the token fails with <code>ValidationException</code> if the request is different, or if another caller reuses it when <code>accessControlConfig</code> names no entries. A token is honored for 8 hours after its first use. When <code>accessControlConfig</code> names no entries and the caller's end user cannot be resolved at the time of the retry, the retry fails with <code>ValidationException</code> even if the first attempt stored traces. To complete them, resend with explicit entries under a new token.</p>
            format (capo_context.types.trace_format.TraceFormat): <p>The format of the documents in <code>traceDocuments</code>. Valid values:</p> <ul> <li> <p> <code>OTEL</code> - OpenTelemetry traces in OTLP/JSON.</p> </li> <li> <p> <code>ANTHROPIC</code> - Claude Code session logs, one log line per document.</p> </li> <li> <p> <code>BEDROCK_CONVERSE</code> - Amazon Bedrock Converse messages, one message (<code>role</code> and <code>content</code>) per document, in conversation order.</p> </li> <li> <p> <code>KIRO</code> - Kiro IDE or Kiro CLI session logs.</p> </li> </ul>
            trace_documents (list[bytes]): <p>The raw trace documents, in the trace schema that <code>format</code> selects. You can send 1–100 documents per call, and each document can be up to 5 MiB (5,242,880 bytes) before encoding. If you use an AWS SDK, pass each document's raw bytes. If you call PutTrace through the agent context's MCP server or another JSON client, send each document as a base64-encoded string.</p>
            agent_context_arns (list[str]): <p>The ARNs of the agent contexts that the traces are about: 1–10 <code>agent-context/</code> ARNs that name at most 5 distinct agent contexts, in this Region and partition, all in your account. If you name more, the request fails with <code>ValidationException</code>. AWS Context authorizes <code>context:PutTrace</code> once for each agent context. If any authorization is denied, the whole call fails with <code>AccessDeniedException</code>, and nothing is stored. After authorization, if trace analysis is disabled for an agent context, the call fails with <code>ValidationException</code>, and nothing is stored.</p>
            trace_metadata (dict[str, str], optional): <p>Client-supplied key-value pairs, stored with the traces as-is. The key <code>analysisMode</code> is reserved. A request that sets it fails with <code>AccessDeniedException</code>.</p>
            access_control_config (capo_context.types.access_control_config.AccessControlConfig, optional): <p>The principals who can see the insights that AWS Context generates from the traces. If you provide entries, the caller is not included unless an entry names it.</p> <p>If you provide no entries (<code>accessControlConfig</code> absent, or <code>accessControlList</code> absent or empty), only the end user that the caller's trusted identity propagation session names can see the insights. If the session names no end user, or there is no session, the call fails with <code>ValidationException</code> and stores nothing. In that case, name the principals, or send <code>ALLOW</code> for <code>*</code> so that every reader of the agent contexts can see the insights.</p> <p>An entry other than <code>*</code> without <code>principalType</code>, a <code>principalId</code> that is not valid Unicode, or entries that total more than 65,536 bytes of UTF-8 are rejected with <code>ValidationException</code>. AWS Context stores principal IDs as given and does not verify them against a directory. A session's access control is the union of its traces' entries. A call that would take that union over 100 entries, or over 65,536 bytes of UTF-8, fails with <code>ValidationException</code> and stores nothing.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Submit agent traces for analysis
            The following example submits two Amazon Bedrock Converse messages from one agent session so that AWS Context can learn from them.

            >>> await client.put_trace(session_id='sales-analytics-session-0142', client_token='9e4b2d7c-1a5f-4c38-b6e0-2f8d3a7c1b95', format='BEDROCK_CONVERSE', trace_documents=['eyJyb2xlIjoidXNlciIsImNvbnRlbnQiOlt7InRleHQiOiJXaGF0IHdlcmUgdG90YWwgc2FsZXMgaW4gdGhlIFdlc3QgcmVnaW9uIGxhc3QgcXVhcnRlcj8ifV19', 'eyJyb2xlIjoiYXNzaXN0YW50IiwiY29udGVudCI6W3sidGV4dCI6IlRvdGFsIHNhbGVzIGluIHRoZSBXZXN0IHJlZ2lvbiBmb3IgUTMgMjAyNiB3ZXJlIDQuMiBtaWxsaW9uIFVTRCwgZnJvbSBzYWxlcy5vcmRlcnMgZmlsdGVyZWQgb24gcmVnaW9uX2NvZGUgV0UuIn1dfQ=='], agent_context_arns=['arn:aws:context:us-east-1:111122223333:agent-context/ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53'], trace_metadata={'agentName': 'sales-analytics-agent', 'agentVersion': '1.4.0'}, access_control_config={'accessControlList': [{'access': 'ALLOW', 'principalId': '*'}]})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.put_trace_request.PutTraceRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.put_trace_response.PutTraceResponse"
        ]:
            import capo_context._operations.context.put_trace

            (
                output,
                http_response,
            ) = await capo_context._operations.context.put_trace.async_put_trace(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.put_trace_request.PutTraceRequest",
        ) -> dict[str, Any]:
            import capo_context.types.put_trace_request

            return capo_context.types.put_trace_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PutTrace", redact_input=_redact_input)
        )
        input_: capo_context.types.put_trace_request.PutTraceRequest = {
            "format": format,
            "trace_documents": trace_documents,
            "agent_context_arns": agent_context_arns,
        }
        if session_id is not None:
            input_["session_id"] = session_id
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if trace_metadata is not None:
            input_["trace_metadata"] = trace_metadata
        if access_control_config is not None:
            input_["access_control_config"] = access_control_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_curation_proposal(
        self,
        *,
        curation_proposal_id: "capo_context.types.curation_proposal_id.CurationProposalId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        revision_id: "capo_context.types.curation_proposal_revision.CurationProposalRevision",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
    ) -> "capo_context.types.reject_curation_proposal_response.RejectCurationProposalResponse":
        """<p>Rejects a curation proposal. Its change is not applied to the agent context.</p>

        Args:
            curation_proposal_id (str): <p>The ID of the proposal to reject.</p>
            agent_context_id (str): <p>The agent context that the proposal belongs to, by its ID or ARN. If the proposal belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>
            revision_id (str): <p>The revisionId the curator observed. A mismatch means a stale view.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry with the same token returns the rejected proposal, and the same token used with another proposal returns a <code>ValidationException</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Reject a curation proposal
            The following example rejects a curation proposal that is waiting for review, so AWS Context doesn't apply its change set to the agent context.

            >>> await client.reject_curation_proposal(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', curation_proposal_id='cp-1331654b3cbad6b265e09a4588a4e32f', revision_id='c4e6a8b0-2d1f-4a3c-9e5b-7d9f1b3a5c7e', client_token='8a1c3e5b-7d9f-4b2d-a6c8-0e2f4a6b8d1c')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.reject_curation_proposal_request.RejectCurationProposalRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.reject_curation_proposal_response.RejectCurationProposalResponse"
        ]:
            import capo_context._operations.context.reject_curation_proposal

            (
                output,
                http_response,
            ) = await capo_context._operations.context.reject_curation_proposal.async_reject_curation_proposal(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectCurationProposal")
        )
        input_: capo_context.types.reject_curation_proposal_request.RejectCurationProposalRequest = {
            "curation_proposal_id": curation_proposal_id,
            "agent_context_id": agent_context_id,
            "revision_id": revision_id,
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

    async def search_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        query: "capo_context.types.search_query.SearchQuery",
        search_type: "capo_context.types.search_agent_context_type.SearchAgentContextType",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        filter: Optional["capo_context.types.search_filter.SearchFilter"] = None,
    ) -> "capo_context.types.search_agent_context_response.SearchAgentContextResponse":
        """<p>Searches an agent context for entities matching a query. Returns ranked entities with relevance scores and metadata. To see the edges around a result node, pass its node ID to TraverseAgentContext.</p>

        Args:
            max_results (int, optional): <p>Maximum number of results to return per page.</p>
            next_token (str, optional): <p>Opaque continuation token from a prior response. Omit on the first page.</p>
            agent_context_id (str): <p>The agent context to search, by ID or full Amazon Resource Name (ARN).</p>
            query (str): <p>The natural-language query or keywords to search for in the agent context. AWS Context interprets it based on <code>searchType</code>: as literal text for <code>KEYWORD</code>, as a semantic concept for <code>SEMANTIC</code>, or as both for <code>AUTO</code>.</p>
            filter (capo_context.types.search_filter.SearchFilter, optional): <p>Optional filter on node attributes: a single comparison, or <code>andAll</code> of comparisons that must all match.</p>
            search_type (capo_context.types.search_agent_context_type.SearchAgentContextType): <p>The search strategy to use. Valid values:</p> <ul> <li> <p> <code>KEYWORD</code> - Full-text keyword matching (BM25).</p> </li> <li> <p> <code>SEMANTIC</code> - Vector similarity of embeddings.</p> </li> <li> <p> <code>AUTO</code> - Keyword matches first, then semantic matches for the remaining results.</p> </li> </ul>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Search an agent context
            The following example runs a semantic search for customer orders and returns the two best-matching nodes, an AWS Glue table and one of its columns.

            >>> await client.search_agent_context(agent_context_id='ac-0123456789abcdef0123456789abcdef', query='customer orders', search_type='SEMANTIC', max_results=5)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.search_agent_context_request.SearchAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.search_agent_context_response.SearchAgentContextResponse"
        ]:
            import capo_context._operations.context.search_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.search_agent_context.async_search_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.search_agent_context_request.SearchAgentContextRequest",
        ) -> dict[str, Any]:
            import capo_context.types.search_agent_context_request

            return capo_context.types.search_agent_context_request._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_context.types.search_agent_context_response.SearchAgentContextResponse",
        ) -> dict[str, Any]:
            import capo_context.types.search_agent_context_response

            return capo_context.types.search_agent_context_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "SearchAgentContext",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_context.types.search_agent_context_request.SearchAgentContextRequest = {
            "agent_context_id": agent_context_id,
            "query": query,
            "search_type": search_type,
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if filter is not None:
            input_["filter"] = filter

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_search_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        query: "capo_context.types.search_query.SearchQuery",
        search_type: "capo_context.types.search_agent_context_type.SearchAgentContextType",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        filter: Optional["capo_context.types.search_filter.SearchFilter"] = None,
    ) -> "AsyncIterator[capo_context.types.search_agent_context_result_entity.SearchAgentContextResultEntity]":
        _token = next_token
        while True:
            _response = await self.search_agent_context(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                agent_context_id=agent_context_id,
                query=query,
                filter=filter,
                search_type=search_type,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def start_ontology_induction(
        self,
        *,
        ontology_name: "capo_context.types.ontology_name.OntologyName",
        input_config: "capo_context.types.ontology_induction_input_config.OntologyInductionInputConfig",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        ontology_description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        seed_ontology_id: Optional[
            "capo_context.types.ontology_identifier.OntologyIdentifier"
        ] = None,
        prompt: Optional[
            "capo_context.types.ontology_induction_prompt.OntologyInductionPrompt"
        ] = None,
        tags: Optional["capo_context.types.tag_map.TagMap"] = None,
        ontology_tags: Optional["capo_context.types.tag_map.TagMap"] = None,
    ) -> "capo_context.types.start_ontology_induction_response.StartOntologyInductionResponse":
        """<p>Starts an ontology induction, which induces a draft ontology from the documents that you provide. The induction runs asynchronously. To get its status, call GetOntologyInduction. When the induction's status is <code>DRAFT</code>, AWS Context has created the ontology as a <code>DRAFT</code>: GetOntologyInduction returns the ontology's ID, and GetOntology returns the draft. To publish the draft, use the AWS Context console. Because AWS Context creates the ontology on your behalf, you need <code>context:CreateOntology</code> permission in addition to <code>context:StartOntologyInduction</code>. If you specify tags, you also need <code>context:TagResource</code> permission.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. A retry of the same request with the same token returns the induction that the first request created, and the same token used with a different request returns a <code>ValidationException</code>. If that induction, or the ontology it created, was deleted since, a retry with the token fails with <code>ConflictException</code>.</p>
            ontology_name (str): <p>The new ontology's display name.</p>
            ontology_description (str, optional): <p>Optional. The new ontology's description. An empty string is the same as none.</p>
            input_config (capo_context.types.ontology_induction_input_config.OntologyInductionInputConfig): <p>The input to induce the ontology from. Set exactly one member.</p>
            seed_ontology_id (str, optional): <p>Optional. An existing ontology to start from, by ID or ARN. If you omit it, AWS Context induces the ontology from the documents alone. The seed must be an ontology that you own, it must be <code>PUBLISHED</code>, and its current version must be derived from a Turtle source document. You also need <code>context:GetOntology</code> permission on the seed. If the seed doesn't exist, the request fails with <code>ResourceNotFoundException</code>. If it can't be used, the request fails with <code>ValidationException</code>. If the seed's source document is deleted while the induction runs, is larger than 400,000 bytes, or doesn't parse, the induction fails with <code>SEED_INVALID</code>.</p>
            prompt (str, optional): <p>Optional. Instructions for the induction.</p>
            tags (dict[str, str], optional): <p>Tags to add to the induction when you create it: up to 200 in the request, of which at most 50 can be user tags. Keys can't start with <code>aws:</code>. To add tags, you also need <code>context:TagResource</code> permission on the new induction. If you specify more than 50 user tags, the request fails with <code>ServiceQuotaExceededException</code>, as on TagResource. If an AWS Organizations tag policy refuses a tag, the request fails with <code>ValidationException</code>. These tags go on the induction only. <code>ontologyTags</code> go on the ontology.</p>
            ontology_tags (dict[str, str], optional): <p>Tags to add to the ontology the induction creates at DRAFT, with the same limits and rules as <code>tags</code>. They are checked here, and supplying them also requires <code>context:TagResource</code> on the new ontology. These tags go on the ontology only. <code>tags</code> go on the induction.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start an ontology induction
            The following example starts an ontology induction from one Markdown document; the induction runs asynchronously and creates a DRAFT ontology when it finishes.

            >>> await client.start_ontology_induction(client_token='8b0e6d4c-2a1f-4c3e-9d7b-5a6f7e8d9c0b', ontology_name='library-catalog', ontology_description='Books, authors, members, and loans for a lending library.', input_config={'documents': [{'name': 'catalog-overview.md', 'contentType': 'MARKDOWN', 'content': 'IyBMaWJyYXJ5IGNhdGFsb2cKCkVhY2ggYm9vayBoYXMgYW4gSVNCTiwgYSB0aXRsZSwgYW5kIG9uZSBvciBtb3JlIGF1dGhvcnMuIE1lbWJlcnMgYm9ycm93IGNvcGllcyBvZiBib29rcyB0aHJvdWdoIGxvYW5zIHRoYXQgaGF2ZSBhIGR1ZSBkYXRlLgo='}]}, prompt='Model books, authors, library members, and loans. Give every type a stable identifier.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.start_ontology_induction_request.StartOntologyInductionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.start_ontology_induction_response.StartOntologyInductionResponse"
        ]:
            import capo_context._operations.context.start_ontology_induction

            (
                output,
                http_response,
            ) = await capo_context._operations.context.start_ontology_induction.async_start_ontology_induction(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.start_ontology_induction_request.StartOntologyInductionRequest",
        ) -> dict[str, Any]:
            import capo_context.types.start_ontology_induction_request

            return (
                capo_context.types.start_ontology_induction_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartOntologyInduction", redact_input=_redact_input),
        )
        input_: capo_context.types.start_ontology_induction_request.StartOntologyInductionRequest = {
            "ontology_name": ontology_name,
            "input_config": input_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if ontology_description is not None:
            input_["ontology_description"] = ontology_description
        if seed_ontology_id is not None:
            input_["seed_ontology_id"] = seed_ontology_id
        if prompt is not None:
            input_["prompt"] = prompt
        if tags is not None:
            input_["tags"] = tags
        if ontology_tags is not None:
            input_["ontology_tags"] = ontology_tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_task(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        input_configuration: "capo_context.types.task_input_configuration.TaskInputConfiguration",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        description: Optional[
            "capo_context.types.task_description.TaskDescription"
        ] = None,
        access_control_config: Optional[
            "capo_context.types.access_control_config.AccessControlConfig"
        ] = None,
    ) -> "capo_context.types.start_task_response.StartTaskResponse":
        """<p>Starts a task that imports a data dictionary, verified queries, or ontologies into an agent context. The task runs asynchronously and records the changes it makes as change sets. GetTask returns its status.</p>

        Args:
            agent_context_id (str): <p>The agent context, as an ID or ARN.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure that the request completes no more than one time. The token is scoped to your account and the agent context. If you reuse a token on the same agent context with different parameters, the request fails with <code>ValidationException</code>.</p>
            description (str, optional): <p>A description of the task. Up to 1,024 characters, with no control characters.</p>
            input_configuration (capo_context.types.task_input_configuration.TaskInputConfiguration): <p>What the task imports. Set exactly one member. The member that you set determines the task's <code>type</code>.</p>
            access_control_config (capo_context.types.access_control_config.AccessControlConfig, optional): <p>Who can see the content that the task adds to the agent context. AWS Context supports only one entry: <code>ALLOW</code> with <code>principalId</code> <code>*</code>, so that every reader of the agent context can see it. If you omit it or send no entries, AWS Context uses that entry. If you name any other principal, include a <code>DENY</code> entry, or send more than one entry, the request fails with <code>ValidationException</code>, and no task is started.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Import a data dictionary into an agent context
            The following example starts a task that imports a CSV data dictionary that describes the columns of a sales table.

            >>> await client.start_task(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', client_token='3c8f1a2e-6b4d-4f9a-8e2c-1d7b5a9f0e64', description='Import the sales data dictionary', input_configuration={'importDataDictionary': {'documents': [{'name': 'sales-columns.csv', 'contentType': 'CSV', 'content': 'Y29sdW1uLHRhYmxlLGRlc2NyaXB0aW9uCm9yZGVyX3RvdGFsLHNhbGVzLm9yZGVycyxPcmRlciBhbW91bnQgaW4gVVNEIGFmdGVyIGRpc2NvdW50cwpyZWdpb25fY29kZSxzYWxlcy5vcmRlcnMsVHdvLWxldHRlciBzYWxlcyByZWdpb24gY29kZQo='}]}})
            Import an ontology into an agent context
            The following example starts a task that imports version 1.2.0 of an ontology into an agent context.

            >>> await client.start_task(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', input_configuration={'importOntology': {'ontologies': [{'ontologyId': 'ont-5b8e1f4a9c2d4e7fb3a6c0d9e8f1a274', 'ontologyVersion': '1.2.0'}]}}, access_control_config={'accessControlList': [{'access': 'ALLOW', 'principalId': '*'}]})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.start_task_request.StartTaskRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.start_task_response.StartTaskResponse"
        ]:
            import capo_context._operations.context.start_task

            (
                output,
                http_response,
            ) = await capo_context._operations.context.start_task.async_start_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.start_task_request.StartTaskRequest",
        ) -> dict[str, Any]:
            import capo_context.types.start_task_request

            return capo_context.types.start_task_request._redact_sensitive(input_)

        def _redact_output(
            output: "capo_context.types.start_task_response.StartTaskResponse",
        ) -> dict[str, Any]:
            import capo_context.types.start_task_response

            return capo_context.types.start_task_response._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "StartTask", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_context.types.start_task_request.StartTaskRequest = {
            "agent_context_id": agent_context_id,
            "input_configuration": input_configuration,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if description is not None:
            input_["description"] = description
        if access_control_config is not None:
            input_["access_control_config"] = access_control_config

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
        resource_arn: "capo_context.types.taggable_resource_arn.TaggableResourceArn",
        tags: "capo_context.types.tag_map.TagMap",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.tag_resource_response.TagResourceResponse":
        """<p>Adds tags to an agent context, connection, curation policy, customer-owned ontology, or ontology induction.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to tag.</p>
            tags (dict[str, str]): <p>The tags to add, 1–200 per request. Keys must not start with <code>aws:</code>.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Add tags to an agent context
            The following example adds two tags to the agent context ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d.

            >>> await client.tag_resource(resource_arn='arn:aws:context:us-east-1:111122223333:agent-context/ac-a1b2c3d4e5f64a7b8c9d0e1f2a3b4c5d', tags={'team': 'sales-analytics', 'environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_context._operations.context.tag_resource

            (
                output,
                http_response,
            ) = await capo_context._operations.context.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_context.types.tag_resource_request.TagResourceRequest = {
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

    async def traverse_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        node_id: "capo_context.types.generic_node_id.GenericNodeId",
        traversal_strategy: "capo_context.types.traversal_strategy.TraversalStrategy",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_context.types.traverse_agent_context_response.TraverseAgentContextResponse":
        """<p>Returns the neighbors of a seed node in an agent context, each with its properties, hop distance, and the edges that connect it to the seed. To get the seed node ID, call SearchAgentContext.</p>

        Args:
            max_results (int, optional): <p>Maximum total neighbors to return per page.</p>
            next_token (str, optional): <p>Opaque continuation token from a prior response. Omit on the first page.</p>
            agent_context_id (str): <p>The agent context to traverse, by ID or full Amazon Resource Name (ARN).</p>
            node_id (str): <p>The ID of the seed node to start traversal from.</p>
            traversal_strategy (capo_context.types.traversal_strategy.TraversalStrategy): <p>Traversal directives: which edge types to follow, direction, and max depth.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Traverse from a node
            The following example follows outgoing HAS_COLUMN edges one hop from an AWS Glue table node, and returns two of the table's columns with the edge that connects each one to the table.

            >>> await client.traverse_agent_context(agent_context_id='ac-0123456789abcdef0123456789abcdef', node_id='glueTable:arn%3Aaws%3Aglue%3Aus-east-1%3A111122223333%3Atable%2Fsales_analytics%2Forders', max_results=2, traversal_strategy={'edgeTypes': ['AWS::CONTEXT::HAS_COLUMN'], 'direction': 'OUTGOING', 'maxDepth': 1})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.traverse_agent_context_request.TraverseAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.traverse_agent_context_response.TraverseAgentContextResponse"
        ]:
            import capo_context._operations.context.traverse_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.traverse_agent_context.async_traverse_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_context.types.traverse_agent_context_response.TraverseAgentContextResponse",
        ) -> dict[str, Any]:
            import capo_context.types.traverse_agent_context_response

            return capo_context.types.traverse_agent_context_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("TraverseAgentContext", redact_output=_redact_output),
        )
        input_: capo_context.types.traverse_agent_context_request.TraverseAgentContextRequest = {
            "agent_context_id": agent_context_id,
            "node_id": node_id,
            "traversal_strategy": traversal_strategy,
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

    async def iter_traverse_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        node_id: "capo_context.types.generic_node_id.GenericNodeId",
        traversal_strategy: "capo_context.types.traversal_strategy.TraversalStrategy",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_context.types.neighbor_node.NeighborNode]":
        _token = next_token
        while True:
            _response = await self.traverse_agent_context(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
                agent_context_id=agent_context_id,
                node_id=node_id,
                traversal_strategy=traversal_strategy,
            )
            _page = _resolve_path(_response, ("items",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def untag_resource(
        self,
        *,
        resource_arn: "capo_context.types.taggable_resource_arn.TaggableResourceArn",
        tag_keys: "capo_context.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
    ) -> "capo_context.types.untag_resource_response.UntagResourceResponse":
        """<p>Removes tags from an agent context, connection, curation policy, customer-owned ontology, or ontology induction.</p>

        Args:
            resource_arn (str): <p>The ARN of the resource to untag.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove, 1–200 per request.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove a tag from a connection
            The following example removes the team tag from the connection conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b.

            >>> await client.untag_resource(resource_arn='arn:aws:context:us-east-1:111122223333:connection/conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b', tag_keys=['team'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_context._operations.context.untag_resource

            (
                output,
                http_response,
            ) = await capo_context._operations.context.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_context.types.untag_resource_request.UntagResourceRequest = {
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

    async def update_agent_context(
        self,
        *,
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        name: Optional["capo_context.types.resource_name.ResourceName"] = None,
        description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        connection_mappings: Optional[
            "capo_context.types.connection_mapping_list.ConnectionMappingList"
        ] = None,
        trace_analysis_config: Optional[
            "capo_context.types.trace_analysis_config.TraceAnalysisConfig"
        ] = None,
        workforce_sign_in_config: Optional[
            "capo_context.types.workforce_sign_in_config.WorkforceSignInConfig"
        ] = None,
        entity_resolution_config: Optional[
            "capo_context.types.entity_resolution_config.EntityResolutionConfig"
        ] = None,
        trusted_identity_sources: Optional[
            "capo_context.types.trusted_identity_source_list.TrustedIdentitySourceList"
        ] = None,
    ) -> "capo_context.types.update_agent_context_response.UpdateAgentContextResponse":
        """<p>Updates an agent context's configuration.</p>

        Args:
            agent_context_id (str): <p>The agent context to update, by its ID or ARN.</p>
            name (str, optional): <p>The new name. If you omit it, the name is unchanged.</p>
            description (str, optional): <p>The new description. Absent leaves the description unchanged. An empty string removes it.</p>
            connection_mappings (list[capo_context.types.connection_mapping.ConnectionMapping], optional): <p>The connection mappings for this agent context, 0–20 entries. If you provide a list, it replaces the stored set: AWS Context removes entries that are not in the list, adds new entries, and overwrites retained entries with exactly the values that you provide, without merging fields. An empty list removes all connection links. If you omit this member, the existing links are unchanged.</p> <p>Each newly referenced connection must exist, be owned by your account, and be <code>ACTIVE</code>. Order is significant. When several connections reach the same AWS Glue Data Catalog table, AWS Context tries the connection mapped first, with its own access, and then the next.</p>
            trace_analysis_config (capo_context.types.trace_analysis_config.TraceAnalysisConfig, optional): <p>Merged into the agent context's trace analysis settings: an absent member leaves its stored value unchanged. <code>status</code> ENABLED requires a role, supplied here or already on the agent context. A role supplied without <code>status</code> requires the agent context's <code>status</code> to read ENABLED.</p>
            workforce_sign_in_config (capo_context.types.workforce_sign_in_config.WorkforceSignInConfig, optional): <p>Merged into the agent context's workforce sign-in settings: an absent member leaves its stored value unchanged. <code>signInUrl</code> replaces the stored URL and reads ENABLED. <code>status</code> DISABLED removes the stored URL. <code>status</code> ENABLED requires a URL, supplied here or already on the agent context.</p>
            entity_resolution_config (capo_context.types.entity_resolution_config.EntityResolutionConfig, optional): <p>Merged into the agent context's entity resolution settings: an absent member leaves its stored value unchanged.</p>
            trusted_identity_sources (list[capo_context.types.trusted_identity_source.TrustedIdentitySource], optional): <p>Identity sources to trust in addition to your account. A present list replaces the stored list, <code>[]</code> clears it so only your account is trusted, and an absent field leaves it unchanged. Order is not significant: a list with the stored entries in another order changes nothing. A change takes effect within about a minute.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Turn on trace analysis for an agent context
            The following example turns on trace analysis for the agent context ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53 with an IAM role in the same account, and updates its description.

            >>> await client.update_agent_context(agent_context_id='ac-3f9c2e7a1b8d4c56a0e4f7b29d1c8e53', description='Sales pipeline, revenue, and forecast tables for the analytics agents.', trace_analysis_config={'status': 'ENABLED', 'traceAnalysisRole': 'arn:aws:iam::111122223333:role/ContextTraceAnalysisRole'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.update_agent_context_request.UpdateAgentContextRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.update_agent_context_response.UpdateAgentContextResponse"
        ]:
            import capo_context._operations.context.update_agent_context

            (
                output,
                http_response,
            ) = await capo_context._operations.context.update_agent_context.async_update_agent_context(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateAgentContext")
        )
        input_: capo_context.types.update_agent_context_request.UpdateAgentContextRequest = {
            "agent_context_id": agent_context_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if connection_mappings is not None:
            input_["connection_mappings"] = connection_mappings
        if trace_analysis_config is not None:
            input_["trace_analysis_config"] = trace_analysis_config
        if workforce_sign_in_config is not None:
            input_["workforce_sign_in_config"] = workforce_sign_in_config
        if entity_resolution_config is not None:
            input_["entity_resolution_config"] = entity_resolution_config
        if trusted_identity_sources is not None:
            input_["trusted_identity_sources"] = trusted_identity_sources

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_change_set(
        self,
        *,
        change_set_id: "capo_context.types.change_set_id.ChangeSetId",
        agent_context_id: "capo_context.types.agent_context_identifier.AgentContextIdentifier",
        change_set_version: "capo_context.types.change_set_version_integer.ChangeSetVersionInteger",
        operations_to_remove: "capo_context.types.change_set_operation_list.ChangeSetOperationList",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
    ) -> "capo_context.types.update_change_set_response.UpdateChangeSetResponse":
        """<p>Drops operations from a change set that is held for curator review. Returns the updated change set.</p>

        Args:
            change_set_id (str): <p>The change set to edit: the <code>changeSetId</code> that GetCurationProposal returns.</p>
            agent_context_id (str): <p>The agent context that the change set belongs to, by its ID or ARN. AWS Context authorizes the request on this agent context's ARN. If the change set belongs to another agent context, the request fails with <code>ResourceNotFoundException</code>.</p>
            change_set_version (int): <p>The change set version that you read with GetChangeSet. The edit applies only if it's still the latest version. Otherwise, the request fails with <code>ConflictException</code>.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to make the request idempotent. For 8 hours, a retry of the same request with the same token returns the change set's latest version without writing again, and the same token used for another change set or a different request returns a <code>ValidationException</code>.</p>
            operations_to_remove (list[capo_context.types.change_set_operation.ChangeSetOperation]): <p>Operations to remove, copied unchanged from <code>ListChangeSetOperations</code>. A retry must resend the same list with the same clientToken.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Drop a link from a change set
            The following example drops one column link from a grounding change set that is held for review, copying the operation unchanged from ListChangeSetOperations, and returns the change set's new version.

            >>> await client.update_change_set(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', change_set_id='cs-6d8f0b2c4e1a4c7d9f3b5e7a9c1d3f5b', change_set_version=1, client_token='2c4e6a8b-0d1f-4c3e-a5b7-9d1f3b5d7f0a', operations_to_remove=[{'put': {'entity': {'edgeId': {'from': 'glueColumn:glueTable%3Aarn%253Aaws%253Aglue%253Aus-east-1%253A111122223333%253Atable%252Fsales_db%252Forders:region_code', 'to': 'iri:https://example.com/ontology/sales%23salesRegion'}}, 'properties': {'edgeType': {'stringValue': 'MAPPED_TO'}}}}])
            Update a change set with a stale version, which fails with ConflictException
            The following example fails with a ConflictException because the change set was edited after the caller read version 1 with GetChangeSet.

            >>> await client.update_change_set(agent_context_id='ac-4f2a9c1e7b3d4a6f8e0c2b5d7a9f1e3c', change_set_id='cs-6d8f0b2c4e1a4c7d9f3b5e7a9c1d3f5b', change_set_version=1, operations_to_remove=[{'put': {'entity': {'edgeId': {'from': 'glueColumn:glueTable%3Aarn%253Aaws%253Aglue%253Aus-east-1%253A111122223333%253Atable%252Fsales_db%252Forders:order_total', 'to': 'iri:https://example.com/ontology/sales%23orderTotal'}}, 'properties': {'edgeType': {'stringValue': 'MAPPED_TO'}}}}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.update_change_set_request.UpdateChangeSetRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.update_change_set_response.UpdateChangeSetResponse"
        ]:
            import capo_context._operations.context.update_change_set

            (
                output,
                http_response,
            ) = await capo_context._operations.context.update_change_set.async_update_change_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_context.types.update_change_set_request.UpdateChangeSetRequest",
        ) -> dict[str, Any]:
            import capo_context.types.update_change_set_request

            return capo_context.types.update_change_set_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateChangeSet", redact_input=_redact_input),
        )
        input_: capo_context.types.update_change_set_request.UpdateChangeSetRequest = {
            "change_set_id": change_set_id,
            "agent_context_id": agent_context_id,
            "change_set_version": change_set_version,
            "operations_to_remove": operations_to_remove,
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

    async def update_connection(
        self,
        *,
        connection_id: "capo_context.types.connection_identifier.ConnectionIdentifier",
        ingestion_config: "capo_context.types.ingestion_config.IngestionConfig",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        name: Optional["capo_context.types.resource_name.ResourceName"] = None,
        scope: Optional["capo_context.types.data_source_scope.DataSourceScope"] = None,
        access_config: Optional["capo_context.types.access_config.AccessConfig"] = None,
        sync_schedule: Optional["capo_context.types.sync_schedule.SyncSchedule"] = None,
        glue_connection_mappings: Optional[
            "capo_context.types.glue_connection_mapping_list.GlueConnectionMappingList"
        ] = None,
        publish: Optional[bool] = None,
    ) -> "capo_context.types.update_connection_response.UpdateConnectionResponse":
        """<p>Updates a connection's configuration.</p>

        Args:
            connection_id (str): <p>The connection to update, by its ID (which starts with <code>conn-</code>) or its ARN.</p>
            name (str, optional): <p>The new name. If you omit it, the name is unchanged.</p>
            scope (capo_context.types.data_source_scope.DataSourceScope, optional): <p>The new ingestion scope for the connection. If you omit it, the existing scope is unchanged. The rules of <code>CreateConnectionRequest.scope</code> apply, with the following additions:</p> <ul> <li> <p>A <code>DATABRICKS</code> or <code>SNOWFLAKE</code> scope names at most one <code>databricksCatalog</code> or <code>snowflakeDatabase</code>, unless the existing scope already names each one.</p> </li> <li> <p>If the stored scope has a selector with a <code>glueService</code> segment, the new scope can't be empty. Every selector that it adds must also have a <code>glueService</code> segment. Otherwise, the request fails with <code>ValidationException</code>. You can keep a selector that the stored scope already has, so resending the stored scope unchanged succeeds.</p> </li> </ul>
            access_config (capo_context.types.access_config.AccessConfig, optional): <p>The updated access configuration for the data source. If you omit it, the existing configuration is unchanged. If you provide one, it replaces the stored configuration, including its variant.</p> <p>For <code>DATABRICKS</code> and <code>SNOWFLAKE</code>, a configuration with no variant clears a stored <code>iamRole</code>, and the connection is then returned with no <code>accessConfig</code>.</p> <p>For <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code>, you cannot add or remove the <code>iamRole</code>. An update that adds an <code>iamRole</code> to a connection stored without one fails with <code>ValidationException</code>. So does an update that provides a configuration without <code>iamRole</code> for a connection that has one. You can replace a stored role with another role. To change how such a connection reads its data source, delete the connection and create it again.</p>
            sync_schedule (capo_context.types.sync_schedule.SyncSchedule, optional): <p>The new sync schedule for a <code>DATABRICKS</code> or <code>SNOWFLAKE</code> source. If you omit it, the existing schedule is unchanged. Not accepted for <code>GLUE_DATA_CATALOG</code> and <code>BEDROCK_KNOWLEDGE_BASE</code> connections.</p>
            ingestion_config (capo_context.types.ingestion_config.IngestionConfig): <p>The ingestion configuration: the IAM role that a data producer assumes to push data into this connection. Required on every update, so that an existing connection always has an ingestion role that AWS Context can authorize. You must have <code>iam:PassRole</code> permission to pass this role to the data producer, and the role must be in your account. You can't clear the role.</p>
            glue_connection_mappings (list[capo_context.types.glue_connection_mapping.GlueConnectionMapping], optional): <p>The AWS Glue connection for each <code>redshiftNamespace</code>, and for each <code>rdsInstance</code> and <code>rdsDatabase</code> pair, in <code>scope</code>. If you omit it, the stored list is kept. A list replaces the stored list, and an empty list clears it. If the update changes <code>scope</code>, or changes the role of a connection to another account's catalog, AWS Context validates the kept list again. The rules are those of <code>CreateConnectionRequest.glueConnectionMappings</code>. You can't change the list of a <code>SNOWFLAKE</code> connection, which is keyed by <code>snowflakeDatabase</code>: omit it or send it unchanged.</p>
            publish (bool, optional): <p>Specifies whether to publish a third-party connection created with <code>publish: false</code>. If <code>true</code>, AWS Context configures catalog synchronization. The connection moves to ACTIVE when AWS Glue finishes provisioning the managed crawler. This has no effect on an ACTIVE connection. <code>false</code> is not accepted, because a connection can't be unpublished. Delete the connection instead.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota. Check the quota that <code>quotaCode</code> names, reduce your usage, and then retry the request.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update the scope of a connection
            The following example adds the marketing_db database to the scope of the connection conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b and keeps its ingestion role, which every update must specify.

            >>> await client.update_connection(connection_id='conn-e5f6a7b8c9d04e1f8a2b3c4d5e6f7a8b', scope={'selectors': [{'path': [{'level': 'glueCatalog', 'id': 'arn:aws:glue:us-east-1:111122223333:catalog'}, {'level': 'glueDatabase', 'id': 'sales_db'}]}, {'path': [{'level': 'glueCatalog', 'id': 'arn:aws:glue:us-east-1:111122223333:catalog'}, {'level': 'glueDatabase', 'id': 'marketing_db'}]}]}, ingestion_config={'roleArn': 'arn:aws:iam::111122223333:role/ContextIngestionRole'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.update_connection_request.UpdateConnectionRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.update_connection_response.UpdateConnectionResponse"
        ]:
            import capo_context._operations.context.update_connection

            (
                output,
                http_response,
            ) = await capo_context._operations.context.update_connection.async_update_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateConnection")
        )
        input_: capo_context.types.update_connection_request.UpdateConnectionRequest = {
            "connection_id": connection_id,
            "ingestion_config": ingestion_config,
        }
        if name is not None:
            input_["name"] = name
        if scope is not None:
            input_["scope"] = scope
        if access_config is not None:
            input_["access_config"] = access_config
        if sync_schedule is not None:
            input_["sync_schedule"] = sync_schedule
        if glue_connection_mappings is not None:
            input_["glue_connection_mappings"] = glue_connection_mappings
        if publish is not None:
            input_["publish"] = publish

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_curation_policy(
        self,
        *,
        curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId",
        revision_id: "capo_context.types.curation_policy_revision.CurationPolicyRevision",
        config_overrides: Optional[AsyncContextClientConfig] = None,
        client_token: Optional["capo_context.types.client_token.ClientToken"] = None,
        name: Optional["capo_context.types.resource_name.ResourceName"] = None,
        description: Optional[
            "capo_context.types.user_defined_string.UserDefinedString"
        ] = None,
        policy_document: Optional["capo_context.types.policy_text.PolicyText"] = None,
        auto_reject_after_seconds: Optional[
            "capo_context.types.auto_reject_after_seconds.AutoRejectAfterSeconds"
        ] = None,
    ) -> "capo_context.types.update_curation_policy_response.UpdateCurationPolicyResponse":
        r"""<p>Updates a curation policy's working copy.</p>

        Args:
            client_token (str, optional): <p>Makes a retry safe: the same token with the same parameters returns the current policy instead of a ConflictException. A token used with different parameters is a ValidationException whose message names <code>clientToken</code>, checked first. A retry with the same parameters after the policy was deleted is a ConflictException.</p>
            curation_policy_id (str): <p>The ID of the curation policy to update.</p>
            revision_id (str): <p>The <code>revisionId</code> of the working copy that you edited, as you last read it. If a concurrent edit advanced the revision, the request fails with <code>ConflictException</code>.</p>
            name (str, optional): <p>The new name. If you omit it, the name is unchanged. This operation updates only the members that you include. You can't use it to clear an optional member.</p>
            description (str, optional): <p>The new description. If you omit it, the description is unchanged.</p>
            policy_document (str, optional): <p>The new Cedar policy document. If you omit it, the document is unchanged.</p>
            auto_reject_after_seconds (int, optional): <p>The new auto-reject window, in seconds, from 86,400 (1 day) to 15,552,000 (180 days). If you omit it, the window is unchanged. You can't clear it with this operation.</p>

        Raises:
            capo_context.errors.access_denied_exception.AccessDeniedException: <p>You don't have sufficient access to perform this operation. Verify that you have permission to perform the operation on the resource.</p>
            capo_context.errors.internal_server_exception.InternalServerException: <p>The request failed because of an internal error. Retry the request.</p>
            capo_context.errors.throttling_exception.ThrottlingException: <p>The request was denied because it exceeded a request rate quota. Wait, then retry the request.</p>
            capo_context.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints of the operation. Correct the input before you retry the request.</p>
            capo_context.errors.conflict_exception.ConflictException: <p>The request conflicts with the current state of the resource. Check the resource's current state before you retry the request.</p>
            capo_context.errors.resource_not_found_exception.ResourceNotFoundException: <p>The specified resource was not found. Check that the ID is correct and that the resource exists in your account and Region.</p>
            capo_context.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a curation policy
            The following example changes the working copy of a curation policy to also hold change sets that ontology grounding generates, and extends the auto-reject window to 14 days.

            >>> await client.update_curation_policy(curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e', revision_id='e3a5c7b9-1d4f-4b6a-8c2e-9f0b1d3a5c7e', policy_document='forbid (\n    principal,\n    action == AWS::Context::Action::"PublishChangeSet",\n    resource is AWS::Context::ChangeSet\n)\nwhen { resource has generatedBy && (resource.generatedBy == AWS::Context::Activity::"TRACE_ANALYSIS" || resource.generatedBy == AWS::Context::Activity::"ONTOLOGY_GROUNDING") };', auto_reject_after_seconds=1209600)
            Update a curation policy with a stale revision ID, which fails with ConflictException
            The following example fails because another edit changed the policy's working copy after the caller last read it, so the revision ID no longer matches.

            >>> await client.update_curation_policy(curation_policy_id='pol-3e7a9c1b5d2f4a6e8b0c2d4f6a8b1c3e', revision_id='8f14e45f-ceea-4e7a-9b1d-2c3a4b5c6d7e', description='Holds trace analysis and ontology grounding changes for review.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_context.types.update_curation_policy_request.UpdateCurationPolicyRequest]",
        ) -> AsyncOperationResponse[
            "capo_context.types.update_curation_policy_response.UpdateCurationPolicyResponse"
        ]:
            import capo_context._operations.context.update_curation_policy

            (
                output,
                http_response,
            ) = await capo_context._operations.context.update_curation_policy.async_update_curation_policy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateCurationPolicy")
        )
        input_: capo_context.types.update_curation_policy_request.UpdateCurationPolicyRequest = {
            "curation_policy_id": curation_policy_id,
            "revision_id": revision_id,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if policy_document is not None:
            input_["policy_document"] = policy_document
        if auto_reject_after_seconds is not None:
            input_["auto_reject_after_seconds"] = auto_reject_after_seconds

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
