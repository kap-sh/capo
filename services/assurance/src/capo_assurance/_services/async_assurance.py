"""Generated from Smithy shape ``com.amazonaws.assurance#Assurance``."""

import datetime
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_assurance._auth._signers
import capo_assurance._auth._sigv4
from capo_assurance._auth._identity import Credentials
from capo_assurance._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_assurance._auth._zapros_handler import AuthMiddleware
from capo_assurance._pagination import resolve_path as _resolve_path
from capo_assurance._resources.assurance.environment_resource import (
    AsyncEnvironmentResource,
)
from capo_assurance._services._aws_config import aaws_config
from capo_assurance._services._pipeline import (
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
    import capo_assurance.types.accept_invitation_input
    import capo_assurance.types.accept_invitation_output
    import capo_assurance.types.activity_aggregation_level_list
    import capo_assurance.types.aggregation_level
    import capo_assurance.types.annotation_summary
    import capo_assurance.types.assessment_filter_list
    import capo_assurance.types.assessment_id
    import capo_assurance.types.assessment_journal_record
    import capo_assurance.types.assessment_mode
    import capo_assurance.types.assessment_outcome_data_point
    import capo_assurance.types.assessment_outcome_period
    import capo_assurance.types.assessment_outcome_stat
    import capo_assurance.types.assessment_report_control_id_list
    import capo_assurance.types.assessment_summary
    import capo_assurance.types.assign_permission_set_input
    import capo_assurance.types.assign_permission_set_output
    import capo_assurance.types.assignment_id
    import capo_assurance.types.assignment_scope_list
    import capo_assurance.types.aws_account_id
    import capo_assurance.types.batch_get_comment_input
    import capo_assurance.types.batch_get_comment_output
    import capo_assurance.types.batch_get_control_input
    import capo_assurance.types.batch_get_control_output
    import capo_assurance.types.batch_get_task_input
    import capo_assurance.types.batch_get_task_output
    import capo_assurance.types.chat_input
    import capo_assurance.types.chat_input_content
    import capo_assurance.types.chat_message
    import capo_assurance.types.chat_output
    import capo_assurance.types.chat_sequence_number
    import capo_assurance.types.chat_session_id
    import capo_assurance.types.chat_session_summary
    import capo_assurance.types.comment_content
    import capo_assurance.types.comment_filter_list
    import capo_assurance.types.comment_id
    import capo_assurance.types.comment_key_list
    import capo_assurance.types.comment_summary
    import capo_assurance.types.connection_filter_list
    import capo_assurance.types.connection_id
    import capo_assurance.types.connection_item
    import capo_assurance.types.connection_item_id
    import capo_assurance.types.connection_provider_config
    import capo_assurance.types.connection_provider_key
    import capo_assurance.types.control_description
    import capo_assurance.types.control_group_summary
    import capo_assurance.types.control_id
    import capo_assurance.types.control_intent_list
    import capo_assurance.types.control_key_list
    import capo_assurance.types.control_reference_list
    import capo_assurance.types.control_summary
    import capo_assurance.types.control_title
    import capo_assurance.types.create_comment_input
    import capo_assurance.types.create_comment_output
    import capo_assurance.types.create_control_group_input
    import capo_assurance.types.create_control_group_output
    import capo_assurance.types.create_control_input
    import capo_assurance.types.create_control_output
    import capo_assurance.types.create_environment_connection_input
    import capo_assurance.types.create_environment_connection_output
    import capo_assurance.types.create_environment_input
    import capo_assurance.types.create_environment_output
    import capo_assurance.types.create_framework_input
    import capo_assurance.types.create_framework_output
    import capo_assurance.types.create_invitation_input
    import capo_assurance.types.create_invitation_output
    import capo_assurance.types.create_permission_set_input
    import capo_assurance.types.create_permission_set_output
    import capo_assurance.types.create_project_input
    import capo_assurance.types.create_project_output
    import capo_assurance.types.delete_comment_input
    import capo_assurance.types.delete_comment_output
    import capo_assurance.types.delete_control_group_input
    import capo_assurance.types.delete_control_group_output
    import capo_assurance.types.delete_control_input
    import capo_assurance.types.delete_control_output
    import capo_assurance.types.delete_environment_connection_input
    import capo_assurance.types.delete_environment_connection_output
    import capo_assurance.types.delete_environment_input
    import capo_assurance.types.delete_environment_output
    import capo_assurance.types.delete_evidence_input
    import capo_assurance.types.delete_evidence_output
    import capo_assurance.types.delete_framework_input
    import capo_assurance.types.delete_framework_output
    import capo_assurance.types.delete_invitation_input
    import capo_assurance.types.delete_invitation_output
    import capo_assurance.types.delete_permission_set_input
    import capo_assurance.types.delete_permission_set_output
    import capo_assurance.types.delete_project_input
    import capo_assurance.types.delete_project_output
    import capo_assurance.types.deregister_organization_delegated_admin_input
    import capo_assurance.types.deregister_organization_delegated_admin_output
    import capo_assurance.types.disable_framework_input
    import capo_assurance.types.disable_framework_output
    import capo_assurance.types.discovered_resource
    import capo_assurance.types.display_order
    import capo_assurance.types.domain_prefix
    import capo_assurance.types.enable_framework_input
    import capo_assurance.types.enable_framework_output
    import capo_assurance.types.enabled_framework_filter_list
    import capo_assurance.types.enabled_framework_summary
    import capo_assurance.types.environment_arn
    import capo_assurance.types.environment_connection_summary
    import capo_assurance.types.environment_description
    import capo_assurance.types.environment_lookup
    import capo_assurance.types.environment_name
    import capo_assurance.types.environment_scope
    import capo_assurance.types.environment_summary
    import capo_assurance.types.evidence_content
    import capo_assurance.types.evidence_description
    import capo_assurance.types.evidence_filter_list
    import capo_assurance.types.evidence_purpose
    import capo_assurance.types.evidence_reference
    import capo_assurance.types.evidence_summary
    import capo_assurance.types.evidence_title
    import capo_assurance.types.export_id
    import capo_assurance.types.framework_description
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_summary
    import capo_assurance.types.framework_title
    import capo_assurance.types.framework_type
    import capo_assurance.types.framework_version
    import capo_assurance.types.get_annotation_input
    import capo_assurance.types.get_annotation_output
    import capo_assurance.types.get_assessment_input
    import capo_assurance.types.get_assessment_output
    import capo_assurance.types.get_assessment_report_content_input
    import capo_assurance.types.get_assessment_report_content_output
    import capo_assurance.types.get_assessment_report_export_input
    import capo_assurance.types.get_assessment_report_export_output
    import capo_assurance.types.get_chat_messages_input
    import capo_assurance.types.get_chat_messages_output
    import capo_assurance.types.get_comment_input
    import capo_assurance.types.get_comment_output
    import capo_assurance.types.get_control_group_input
    import capo_assurance.types.get_control_group_output
    import capo_assurance.types.get_control_input
    import capo_assurance.types.get_control_output
    import capo_assurance.types.get_control_status_input
    import capo_assurance.types.get_control_status_output
    import capo_assurance.types.get_environment_input
    import capo_assurance.types.get_environment_output
    import capo_assurance.types.get_evidence_content_input
    import capo_assurance.types.get_evidence_content_output
    import capo_assurance.types.get_evidence_input
    import capo_assurance.types.get_evidence_output
    import capo_assurance.types.get_framework_input
    import capo_assurance.types.get_framework_output
    import capo_assurance.types.get_invitation_input
    import capo_assurance.types.get_invitation_output
    import capo_assurance.types.get_permission_set_input
    import capo_assurance.types.get_permission_set_output
    import capo_assurance.types.get_project_input
    import capo_assurance.types.get_project_output
    import capo_assurance.types.get_resource_activities_query_results_input
    import capo_assurance.types.get_resource_activities_query_results_output
    import capo_assurance.types.get_task_input
    import capo_assurance.types.get_task_output
    import capo_assurance.types.iam_role_arn
    import capo_assurance.types.identity_store_config
    import capo_assurance.types.identity_store_update
    import capo_assurance.types.inbound_invitation_summary
    import capo_assurance.types.invitation_status
    import capo_assurance.types.invitation_summary
    import capo_assurance.types.invitee_account_id
    import capo_assurance.types.justification
    import capo_assurance.types.kms_key_arn
    import capo_assurance.types.link_mode
    import capo_assurance.types.list_assessment_annotations_input
    import capo_assurance.types.list_assessment_annotations_output
    import capo_assurance.types.list_assessment_journal_records_input
    import capo_assurance.types.list_assessment_journal_records_output
    import capo_assurance.types.list_assessment_outcomes_input
    import capo_assurance.types.list_assessment_outcomes_output
    import capo_assurance.types.list_assessments_input
    import capo_assurance.types.list_assessments_output
    import capo_assurance.types.list_chat_sessions_input
    import capo_assurance.types.list_chat_sessions_output
    import capo_assurance.types.list_comments_input
    import capo_assurance.types.list_comments_output
    import capo_assurance.types.list_connection_items_input
    import capo_assurance.types.list_connection_items_output
    import capo_assurance.types.list_control_groups_input
    import capo_assurance.types.list_control_groups_output
    import capo_assurance.types.list_control_resources_input
    import capo_assurance.types.list_control_resources_output
    import capo_assurance.types.list_controls_input
    import capo_assurance.types.list_controls_output
    import capo_assurance.types.list_discovered_resources_input
    import capo_assurance.types.list_discovered_resources_output
    import capo_assurance.types.list_enabled_frameworks_input
    import capo_assurance.types.list_enabled_frameworks_output
    import capo_assurance.types.list_environment_connections_input
    import capo_assurance.types.list_environment_connections_output
    import capo_assurance.types.list_environments_input
    import capo_assurance.types.list_environments_output
    import capo_assurance.types.list_evidence_annotations_input
    import capo_assurance.types.list_evidence_annotations_output
    import capo_assurance.types.list_evidence_input
    import capo_assurance.types.list_evidence_output
    import capo_assurance.types.list_frameworks_input
    import capo_assurance.types.list_frameworks_output
    import capo_assurance.types.list_inbound_invitations_input
    import capo_assurance.types.list_inbound_invitations_output
    import capo_assurance.types.list_outbound_invitations_input
    import capo_assurance.types.list_outbound_invitations_output
    import capo_assurance.types.list_permission_set_assignments_input
    import capo_assurance.types.list_permission_set_assignments_output
    import capo_assurance.types.list_permission_sets_input
    import capo_assurance.types.list_permission_sets_output
    import capo_assurance.types.list_projects_input
    import capo_assurance.types.list_projects_output
    import capo_assurance.types.list_tags_for_resource_input
    import capo_assurance.types.list_tags_for_resource_output
    import capo_assurance.types.list_task_history_input
    import capo_assurance.types.list_task_history_output
    import capo_assurance.types.list_tasks_input
    import capo_assurance.types.list_tasks_output
    import capo_assurance.types.max_results
    import capo_assurance.types.optional_kms_key_arn
    import capo_assurance.types.organizational_unit_id_list
    import capo_assurance.types.organizational_unit_ids_update
    import capo_assurance.types.pagination_token
    import capo_assurance.types.permission_set_assignment
    import capo_assurance.types.permission_set_description
    import capo_assurance.types.permission_set_id
    import capo_assurance.types.permission_set_name
    import capo_assurance.types.permission_set_summary
    import capo_assurance.types.permissions_list
    import capo_assurance.types.principal_id
    import capo_assurance.types.principal_type
    import capo_assurance.types.project_name
    import capo_assurance.types.project_summary
    import capo_assurance.types.publish_framework_input
    import capo_assurance.types.publish_framework_output
    import capo_assurance.types.put_control_status_override_input
    import capo_assurance.types.put_control_status_override_output
    import capo_assurance.types.put_evidence_input
    import capo_assurance.types.put_evidence_output
    import capo_assurance.types.region_list
    import capo_assurance.types.register_organization_delegated_admin_input
    import capo_assurance.types.register_organization_delegated_admin_output
    import capo_assurance.types.reject_invitation_input
    import capo_assurance.types.reject_invitation_output
    import capo_assurance.types.requirement_id
    import capo_assurance.types.requirement_list
    import capo_assurance.types.resource_activities_entry
    import capo_assurance.types.resource_activities_filter_list
    import capo_assurance.types.resource_activities_query_id
    import capo_assurance.types.resource_arn
    import capo_assurance.types.resource_filters_list
    import capo_assurance.types.resource_identifier
    import capo_assurance.types.revoke_permission_set_input
    import capo_assurance.types.revoke_permission_set_output
    import capo_assurance.types.start_assessment_input
    import capo_assurance.types.start_assessment_output
    import capo_assurance.types.start_assessment_report_export_input
    import capo_assurance.types.start_assessment_report_export_output
    import capo_assurance.types.start_resource_activities_query_input
    import capo_assurance.types.start_resource_activities_query_output
    import capo_assurance.types.status_override_type
    import capo_assurance.types.tag_key_list
    import capo_assurance.types.tag_list
    import capo_assurance.types.tag_resource_input
    import capo_assurance.types.tag_resource_output
    import capo_assurance.types.task_filter_list
    import capo_assurance.types.task_history_entry
    import capo_assurance.types.task_id
    import capo_assurance.types.task_key_list
    import capo_assurance.types.task_priority
    import capo_assurance.types.task_status
    import capo_assurance.types.task_summary
    import capo_assurance.types.untag_resource_input
    import capo_assurance.types.untag_resource_output
    import capo_assurance.types.update_comment_input
    import capo_assurance.types.update_comment_output
    import capo_assurance.types.update_control_group_input
    import capo_assurance.types.update_control_group_output
    import capo_assurance.types.update_control_input
    import capo_assurance.types.update_control_output
    import capo_assurance.types.update_environment_input
    import capo_assurance.types.update_environment_output
    import capo_assurance.types.update_evidence_input
    import capo_assurance.types.update_evidence_output
    import capo_assurance.types.update_framework_input
    import capo_assurance.types.update_framework_output
    import capo_assurance.types.update_permission_set_input
    import capo_assurance.types.update_permission_set_output
    import capo_assurance.types.update_project_input
    import capo_assurance.types.update_project_output
    import capo_assurance.types.update_task_input
    import capo_assurance.types.update_task_output
    import capo_assurance.types.workflow_type


class AsyncAssuranceClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAssuranceClient:
    """A client for the ``Assurance`` service.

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
        self._config = AsyncAssuranceClientConfig(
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
        self.environment_resource = AsyncEnvironmentResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAssuranceClientConfig = config_overrides or {}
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

    async def accept_invitation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.accept_invitation_output.AcceptInvitationOutput":
        """<p>Accepts a pending invitation to connect your account to an environment. To use this operation, you must have permission to call <code>iam:CreateServiceLinkedRole</code>.</p> <p>The invitation becomes ACTIVE when AWS Assurance can assume its service-linked role in your account. If AWS Assurance can't create or assume the role, the request fails and the invitation stays PENDING.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment that sent the invitation. At most one active or pending invitation exists for a given account and environment at a time.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Accept an invitation
            Accepts the invitation to connect the payments team's member account to the governance environment with the AWS Assurance service-linked role.

            >>> await client.accept_invitation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.accept_invitation_input.AcceptInvitationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.accept_invitation_output.AcceptInvitationOutput"
        ]:
            import capo_assurance._operations.assurance.accept_invitation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.accept_invitation.async_accept_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AcceptInvitation")
        )
        input_: capo_assurance.types.accept_invitation_input.AcceptInvitationInput = {
            "environment_arn": environment_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def assign_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        principal_type: "capo_assurance.types.principal_type.PrincipalType",
        principal_id: "capo_assurance.types.principal_id.PrincipalId",
        permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        scopes: Optional[
            "capo_assurance.types.assignment_scope_list.AssignmentScopeList"
        ] = None,
    ) -> "capo_assurance.types.assign_permission_set_output.AssignPermissionSetOutput":
        """<p>Assigns a permission set to a principal with optional scopes.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            principal_type (capo_assurance.types.principal_type.PrincipalType): <p>The type of principal the permission set is assigned to.</p>
            principal_id (str): <p>The unique identifier of the principal the permission set is assigned to.</p>
            permission_set_id (str): <p>The identifier of the permission set.</p>
            scopes (list[capo_assurance.types.assignment_scope.AssignmentScope], optional): <p>The scopes the assignment applies to.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Assign a permission set
            Assigns the payments auditor permission set to an auditor's IAM Identity Center user, scoped to the payments-prod project.

            >>> await client.assign_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', principal_type='USER', principal_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE12345', permission_set_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888', scopes=[{'type': 'PROJECT', 'id': 'payments-prod'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.assign_permission_set_input.AssignPermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.assign_permission_set_output.AssignPermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.assign_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.assign_permission_set.async_assign_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("AssignPermissionSet")
        )
        input_: capo_assurance.types.assign_permission_set_input.AssignPermissionSetInput = {
            "environment_arn": environment_arn,
            "principal_type": principal_type,
            "principal_id": principal_id,
            "permission_set_id": permission_set_id,
        }
        if scopes is not None:
            input_["scopes"] = scopes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_comment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        keys: "capo_assurance.types.comment_key_list.CommentKeyList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.batch_get_comment_output.BatchGetCommentOutput":
        """<p>Retrieves multiple comments in a single request. Use it instead of calling <code>GetComment</code> for each comment. If the operation can't return a comment, it lists the comment in <code>errors</code> and still succeeds.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            keys (list[capo_assurance.types.comment_key.CommentKey]): <p>The comments to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Batch get comments on a control
            Retrieves several comments on a control in one request during the PCI DSS review.

            >>> await client.batch_get_comment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', keys=[{'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '8.2.1', 'commentId': '1773484200000'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.batch_get_comment_input.BatchGetCommentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.batch_get_comment_output.BatchGetCommentOutput"
        ]:
            import capo_assurance._operations.assurance.batch_get_comment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.batch_get_comment.async_batch_get_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.batch_get_comment_output.BatchGetCommentOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.batch_get_comment_output

            return capo_assurance.types.batch_get_comment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetComment", redact_output=_redact_output),
        )
        input_: capo_assurance.types.batch_get_comment_input.BatchGetCommentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "keys": keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_control(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        keys: "capo_assurance.types.control_key_list.ControlKeyList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.batch_get_control_output.BatchGetControlOutput":
        """<p>Retrieves multiple controls in a single request. Use it instead of calling <code>GetControl</code> for each control. If the operation can't return a control, it lists the control in <code>errors</code> and still succeeds.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            keys (list[capo_assurance.types.control_key.ControlKey]): <p>The controls to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Batch get controls
            Retrieves several PCI DSS controls in one request while scoping the payments-prod assessment, with any control that could not be returned reported per item.

            >>> await client.batch_get_control(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', keys=[{'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '8.2.1'}, {'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '99.1.1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.batch_get_control_input.BatchGetControlInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.batch_get_control_output.BatchGetControlOutput"
        ]:
            import capo_assurance._operations.assurance.batch_get_control

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.batch_get_control.async_batch_get_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetControl")
        )
        input_: capo_assurance.types.batch_get_control_input.BatchGetControlInput = {
            "environment_arn": environment_arn,
            "keys": keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def batch_get_task(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        keys: "capo_assurance.types.task_key_list.TaskKeyList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.batch_get_task_output.BatchGetTaskOutput":
        """<p>Retrieves multiple tasks in a single request. Use it instead of calling <code>GetTask</code> for each task. If the operation can't return a task, it lists the task in <code>errors</code> and still succeeds.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            keys (list[capo_assurance.types.task_key.TaskKey]): <p>The tasks to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get multiple tasks
            Retrieves several payments-prod PCI-DSS remediation tasks in one request instead of calling GetTask for each.

            >>> await client.batch_get_task(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', keys=[{'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '8.2.1', 'taskId': 'a1b2c3d4-5678-90ab-cdef-EXAMPLE66666'}, {'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '8.2.1', 'taskId': 'a1b2c3d4-5678-90ab-cdef-EXAMPLE88888'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.batch_get_task_input.BatchGetTaskInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.batch_get_task_output.BatchGetTaskOutput"
        ]:
            import capo_assurance._operations.assurance.batch_get_task

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.batch_get_task.async_batch_get_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.batch_get_task_output.BatchGetTaskOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.batch_get_task_output

            return capo_assurance.types.batch_get_task_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("BatchGetTask", redact_output=_redact_output),
        )
        input_: capo_assurance.types.batch_get_task_input.BatchGetTaskInput = {
            "environment_arn": environment_arn,
            "project": project,
            "keys": keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def chat(
        self,
        *,
        message: "capo_assurance.types.chat_input_content.ChatInputContent",
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        session_id: Optional[
            "capo_assurance.types.chat_session_id.ChatSessionId"
        ] = None,
        expected_sequence_number: Optional[
            "capo_assurance.types.chat_sequence_number.ChatSequenceNumber"
        ] = None,
    ) -> "capo_assurance.types.chat_output.ChatOutput":
        """<p>Starts a streaming chat turn with the AWS Assurance agent. Returns an event stream of chat events, including chunks, tool calls, and errors.</p>

        Args:
            message (str): <p>The chat message to send to the AWS Assurance agent.</p>
            session_id (str, optional): <p>The session to continue. Pass the <code>sessionId</code> returned by a previous <code>Chat</code> call to continue that session. If you omit it, AWS Assurance starts a new session. If the session doesn't exist or has expired, the operation returns <code>ResourceNotFoundException</code>. If the format isn't valid, the operation returns <code>ValidationException</code>.</p>
            environment_arn (str): <p>The ARN of this governance environment.</p>
            expected_sequence_number (int, optional): <p>The sequence number of the last message you received. If the service detects a more recent sequence number, the request fails with <code>ConflictException</code>, indicating a concurrent update.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p>The request would exceed a service quota.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Continue a chat session
            Sends a follow-up question to the AWS Assurance agent to review the open controls in a PCI-DSS assessment.

            >>> await client.chat(message='Summarize the open controls in my PCI-DSS assessment.', session_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888', environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', expected_sequence_number=2)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.chat_input.ChatInput]",
        ) -> AsyncOperationResponse["capo_assurance.types.chat_output.ChatOutput"]:
            import capo_assurance._operations.assurance.chat

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.chat.async_chat(
                req.options, req.input
            )
            awatch_event_stream(output, "event_stream", req.options)
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.chat_input.ChatInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.chat_input

            return capo_assurance.types.chat_input._redact_sensitive(input_)

        def _redact_output(
            output: "capo_assurance.types.chat_output.ChatOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.chat_output

            return capo_assurance.types.chat_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "Chat", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_assurance.types.chat_input.ChatInput = {
            "message": message,
            "environment_arn": environment_arn,
        }
        if session_id is not None:
            input_["session_id"] = session_id
        if expected_sequence_number is not None:
            input_["expected_sequence_number"] = expected_sequence_number

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        return response.output

    async def create_comment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        task_id: Optional["capo_assurance.types.task_id.TaskId"] = None,
        content: Optional["capo_assurance.types.comment_content.CommentContent"] = None,
    ) -> "capo_assurance.types.create_comment_output.CreateCommentOutput":
        """<p>Adds a new comment to a specific control.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            task_id (str, optional): <p>The identifier of the task to scope the comment to. Optional.</p>
            content (str, optional): <p>The free-text content of the comment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Add a comment to a control
            Adds a reviewer note to a control in the payments-prod project's PCI DSS assessment.

            >>> await client.create_comment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', task_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE66666', content='Attach the Q1 cardholder data environment scan as evidence for this control.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_comment_input.CreateCommentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_comment_output.CreateCommentOutput"
        ]:
            import capo_assurance._operations.assurance.create_comment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_comment.async_create_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.create_comment_input.CreateCommentInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.create_comment_input

            return capo_assurance.types.create_comment_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateComment", redact_input=_redact_input),
        )
        input_: capo_assurance.types.create_comment_input.CreateCommentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }
        if task_id is not None:
            input_["task_id"] = task_id
        if content is not None:
            input_["content"] = content

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_control(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        parent_control_id: "capo_assurance.types.control_id.ControlID",
        title: "capo_assurance.types.control_title.ControlTitle",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        description: Optional[
            "capo_assurance.types.control_description.ControlDescription"
        ] = None,
        requirements: Optional[
            "capo_assurance.types.requirement_list.RequirementList"
        ] = None,
        display_order: Optional[
            "capo_assurance.types.display_order.DisplayOrder"
        ] = None,
        control_intents: Optional[
            "capo_assurance.types.control_intent_list.ControlIntentList"
        ] = None,
        workflow_type: Optional[
            "capo_assurance.types.workflow_type.WorkflowType"
        ] = None,
    ) -> "capo_assurance.types.create_control_output.CreateControlOutput":
        """<p>Creates a leaf control, which is a control with no child controls, in a custom framework.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            parent_control_id (str): <p>The identifier of the parent control group.</p>
            title (str): <p>The display name for the control.</p>
            description (str, optional): <p>A description of the control.</p>
            requirements (list[capo_assurance.types.requirement.Requirement], optional): <p>The individual checks an assessment scores for this control. Assign each one an <code>id</code> that findings, assessment results, and remediation tasks reference.</p>
            display_order (int, optional): <p>The ordering key that determines the display sequence within the framework.</p>
            control_intents (list[str], optional): <p>The technical control intents that classify how an assessment evaluates this leaf control. Supplying at least one intent makes the control eligible for automated scanning. Leaf controls only.</p>
            workflow_type (capo_assurance.types.workflow_type.WorkflowType, optional): <p>The optional evaluation workflow type. When omitted and controlIntents are present, the service defaults this to automated-scan. Leaf controls only.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a control
            Creates a leaf control in the payments team's custom framework while it is still a draft, with a requirement the payments-prod assessment will score.

            >>> await client.create_control(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1.1', parent_control_id='PAY-1', title='Encrypt cardholder data at rest', description='Requires that stored cardholder data is encrypted with a customer-managed key.', requirements=[{'id': 'PAY-1.1-R1', 'description': 'Confirm that storage holding cardholder data has encryption enabled.'}], display_order=1, control_intents=['storageEncryptionConfiguration'], workflow_type='automated-scan')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_control_input.CreateControlInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_control_output.CreateControlOutput"
        ]:
            import capo_assurance._operations.assurance.create_control

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_control.async_create_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateControl")
        )
        input_: capo_assurance.types.create_control_input.CreateControlInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "parent_control_id": parent_control_id,
            "title": title,
        }
        if description is not None:
            input_["description"] = description
        if requirements is not None:
            input_["requirements"] = requirements
        if display_order is not None:
            input_["display_order"] = display_order
        if control_intents is not None:
            input_["control_intents"] = control_intents
        if workflow_type is not None:
            input_["workflow_type"] = workflow_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_control_group(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        title: "capo_assurance.types.control_title.ControlTitle",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        description: Optional[
            "capo_assurance.types.control_description.ControlDescription"
        ] = None,
        display_order: Optional[
            "capo_assurance.types.display_order.DisplayOrder"
        ] = None,
    ) -> "capo_assurance.types.create_control_group_output.CreateControlGroupOutput":
        """<p>Creates a control group within a custom framework.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control group ID (for example, "A.1").</p>
            title (str): <p>The display name for the control group.</p>
            description (str, optional): <p>A description of the control group.</p>
            display_order (int, optional): <p>The ordering key that determines the display sequence within the framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a control group
            Creates a control group in the payments team's custom framework while it is still a draft, to organize the controls it will track for payments-prod alongside PCI DSS.

            >>> await client.create_control_group(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1', title='Payments data protection', description='Custom controls the payments team tracks for cardholder data handling.', display_order=1)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_control_group_input.CreateControlGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_control_group_output.CreateControlGroupOutput"
        ]:
            import capo_assurance._operations.assurance.create_control_group

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_control_group.async_create_control_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateControlGroup")
        )
        input_: capo_assurance.types.create_control_group_input.CreateControlGroupInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "title": title,
        }
        if description is not None:
            input_["description"] = description
        if display_order is not None:
            input_["display_order"] = display_order

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_environment(
        self,
        *,
        environment_name: "capo_assurance.types.environment_name.EnvironmentName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        description: Optional[
            "capo_assurance.types.environment_description.EnvironmentDescription"
        ] = None,
        domain_prefix: Optional[
            "capo_assurance.types.domain_prefix.DomainPrefix"
        ] = None,
        operator_role: Optional["capo_assurance.types.iam_role_arn.IamRoleArn"] = None,
        identity_store: Optional[
            "capo_assurance.types.identity_store_config.IdentityStoreConfig"
        ] = None,
        kms_key_arn: Optional["capo_assurance.types.kms_key_arn.KmsKeyArn"] = None,
        regions: Optional["capo_assurance.types.region_list.RegionList"] = None,
        environment_scope: Optional[
            "capo_assurance.types.environment_scope.EnvironmentScope"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_assurance.types.organizational_unit_id_list.OrganizationalUnitIdList"
        ] = None,
        tags: Optional["capo_assurance.types.tag_list.TagList"] = None,
    ) -> "capo_assurance.types.create_environment_output.CreateEnvironmentOutput":
        """<p>Creates a new governance environment with the specified name and service role. If you provide <code>identityStore</code>, AWS Assurance creates an IAM Identity Center managed application for the environment.</p>

        Args:
            environment_name (str): <p>The name of the environment.</p>
            description (str, optional): <p>A description of the environment.</p>
            domain_prefix (str, optional): <p>The optional custom domain prefix for the environment portal URL. The prefix must be unique within the AWS Region. If you don't specify a prefix, AWS Assurance uses the environment ID. You can't change the prefix after you create the environment.</p>
            operator_role (str, optional): <p>The AWS Identity and Access Management (IAM) role that AWS Assurance assumes to issue temporary credentials to operators who use your application. You must specify this role to support operator sessions. The role's trust policy must allow the AWS Assurance service principal to call <code>sts:AssumeRole</code>.</p>
            identity_store (capo_assurance.types.identity_store_config.IdentityStoreConfig, optional): <p>The identity store configuration.</p>
            kms_key_arn (str, optional): <p>The ARN of an optional AWS KMS key that encrypts evidence. The AWS Assurance service role must have <code>kms:Decrypt</code> and <code>kms:GenerateDataKey</code> permissions on this key.</p>
            regions (list[str], optional): <p>The AWS Regions to evaluate across. When empty or omitted, the environment evaluates all generally available Regions in the partition. Applies to all accounts in scope.</p>
            environment_scope (capo_assurance.types.environment_scope.EnvironmentScope, optional): <p>The set of AWS accounts that the new environment evaluates. If you omit the scope, AWS Assurance uses <code>SINGLE_ACCOUNT</code>. Valid values:</p> <ul> <li> <p> <code>ORGANIZATION</code> – Evaluates the member accounts in your organization in AWS Organizations. Call this operation from the management account or a delegated administrator account, with trusted access for AWS Assurance turned on.</p> </li> <li> <p> <code>SINGLE_ACCOUNT</code> – Evaluates only the account where you create the environment.</p> </li> </ul>
            organizational_unit_ids (list[str], optional): <p>The organizational units to scope the organization environment's evaluation to. Only valid when the environment scope is ORGANIZATION. When omitted, the entire organization is in scope. Must contain at least one OU when provided. Accounts in nested OUs under a listed OU are included.</p>
            tags (list[capo_assurance.types.tag.Tag], optional): <p>The tags attached to the resource, as key-value pairs.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a governance environment
            Creates a single-account governance environment for the payments team to run its PCI-DSS assessment.

            >>> await client.create_environment(environment_name='payments-governance', description="Governance environment for the payments team's PCI-DSS assessment.", domain_prefix='payments-prod', environment_scope='SINGLE_ACCOUNT')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_environment_input.CreateEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_environment_output.CreateEnvironmentOutput"
        ]:
            import capo_assurance._operations.assurance.create_environment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_environment.async_create_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateEnvironment")
        )
        input_: capo_assurance.types.create_environment_input.CreateEnvironmentInput = {
            "environment_name": environment_name
        }
        if description is not None:
            input_["description"] = description
        if domain_prefix is not None:
            input_["domain_prefix"] = domain_prefix
        if operator_role is not None:
            input_["operator_role"] = operator_role
        if identity_store is not None:
            input_["identity_store"] = identity_store
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if regions is not None:
            input_["regions"] = regions
        if environment_scope is not None:
            input_["environment_scope"] = environment_scope
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_environment_connection(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        provider_config: "capo_assurance.types.connection_provider_config.ConnectionProviderConfig",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.create_environment_connection_output.CreateEnvironmentConnectionOutput":
        """<p>Creates a connection between a governance environment and an evidence source. Specify the source in <code>providerConfig</code>.</p> <p>If you call this operation again for a source that is already connected, AWS Assurance returns the current status of the connection and doesn't create a second one.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            provider_config (capo_assurance.types.connection_provider_config.ConnectionProviderConfig): <p>The evidence source to connect. Set exactly one member.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create an S3 evidence connection
            Creates an Amazon S3 connection so the payments team can collect PCI-DSS evidence from a bucket into the governance environment.

            >>> await client.create_environment_connection(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', provider_config={'s3': {'sourceUri': 's3://payments-prod-evidence/pci-dss/', 'expectedBucketOwner': '111122223333'}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_environment_connection_input.CreateEnvironmentConnectionInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_environment_connection_output.CreateEnvironmentConnectionOutput"
        ]:
            import capo_assurance._operations.assurance.create_environment_connection

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_environment_connection.async_create_environment_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.create_environment_connection_output.CreateEnvironmentConnectionOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.create_environment_connection_output

            return capo_assurance.types.create_environment_connection_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "CreateEnvironmentConnection", redact_output=_redact_output
            ),
        )
        input_: capo_assurance.types.create_environment_connection_input.CreateEnvironmentConnectionInput = {
            "environment_arn": environment_arn,
            "provider_config": provider_config,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        title: Optional["capo_assurance.types.framework_title.FrameworkTitle"] = None,
        description: Optional[
            "capo_assurance.types.framework_description.FrameworkDescription"
        ] = None,
    ) -> "capo_assurance.types.create_framework_output.CreateFrameworkOutput":
        """<p>Creates a custom framework. The framework name must not start with <code>AWS:</code>. New frameworks are created in <code>PENDING</code> status. Use <code>PublishFramework</code> to make them <code>ACTIVE</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the framework. The name must not start with <code>AWS:</code>.</p>
            framework_version (str): <p>The version that you assign to the framework.</p>
            title (str, optional): <p>The human-readable title of the framework.</p>
            description (str, optional): <p>A description of the framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a custom framework
            Creates a custom PCI-DSS framework in a governance environment for the payments team assessment.

            >>> await client.create_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', title='Payments PCI-DSS v4 Framework', description='Custom control framework for the payments team PCI-DSS v4 assessment.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_framework_input.CreateFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_framework_output.CreateFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.create_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_framework.async_create_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateFramework")
        )
        input_: capo_assurance.types.create_framework_input.CreateFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
        }
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_invitation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        invitee_account_id: "capo_assurance.types.invitee_account_id.InviteeAccountId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.create_invitation_output.CreateInvitationOutput":
        """<p>Creates a pending invitation for a customer account to connect to an environment. Call this operation from the account that owns the environment.</p> <p>At most one non-terminal (PENDING or ACTIVE) invitation can exist per <code>(environment, inviteeAccountId)</code> pair. If you call this operation when a non-terminal invitation already exists, the service returns <code>ConflictException</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            invitee_account_id (str): <p>The ID of the invited AWS account.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invite an account to an environment
            Invites the payments team's member account to connect to the governance environment running the PCI-DSS assessment.

            >>> await client.create_invitation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', invitee_account_id='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_invitation_input.CreateInvitationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_invitation_output.CreateInvitationOutput"
        ]:
            import capo_assurance._operations.assurance.create_invitation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_invitation.async_create_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateInvitation")
        )
        input_: capo_assurance.types.create_invitation_input.CreateInvitationInput = {
            "environment_arn": environment_arn,
            "invitee_account_id": invitee_account_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        name: "capo_assurance.types.permission_set_name.PermissionSetName",
        permissions: "capo_assurance.types.permissions_list.PermissionsList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        description: Optional[
            "capo_assurance.types.permission_set_description.PermissionSetDescription"
        ] = None,
    ) -> "capo_assurance.types.create_permission_set_output.CreatePermissionSetOutput":
        """<p>Creates a new permission set in the environment. Returns the identifier the service assigned to it; retrieve its attributes with GetPermissionSet.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            name (str): <p>The name of the permission set.</p>
            description (str, optional): <p>A description of the permission set.</p>
            permissions (list[str]): <p>The permissions granted by the permission set.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a permission set
            Creates a permission set for the payments compliance team running a PCI-DSS assessment.

            >>> await client.create_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', name='Payments Auditor', description='Access for the payments compliance team to review the PCI-DSS assessment and manage its projects.', permissions=['view_assessments', 'manage_projects'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_permission_set_input.CreatePermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_permission_set_output.CreatePermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.create_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_permission_set.async_create_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreatePermissionSet")
        )
        input_: capo_assurance.types.create_permission_set_input.CreatePermissionSetInput = {
            "environment_arn": environment_arn,
            "name": name,
            "permissions": permissions,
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

    async def create_project(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        resource_filters: Optional[
            "capo_assurance.types.resource_filters_list.ResourceFiltersList"
        ] = None,
    ) -> "capo_assurance.types.create_project_output.CreateProjectOutput":
        """<p>Creates a new project with a list of resources in a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            resource_filters (list[str], optional): <p>The filters that determine which resources are in scope.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a project
            Creates the payments-prod project scoped to the account's payment-processing resources so a PCI-DSS assessment can track them.

            >>> await client.create_project(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', resource_filters=['tag:app=payments-prod', 'region:us-east-1 resourcetype:rds:db'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.create_project_input.CreateProjectInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.create_project_output.CreateProjectOutput"
        ]:
            import capo_assurance._operations.assurance.create_project

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.create_project.async_create_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("CreateProject")
        )
        input_: capo_assurance.types.create_project_input.CreateProjectInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
        if resource_filters is not None:
            input_["resource_filters"] = resource_filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_comment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        comment_id: "capo_assurance.types.comment_id.CommentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_comment_output.DeleteCommentOutput":
        """<p>Deletes a specific comment by its identifying fields.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            comment_id (str): <p>The unique identifier of the comment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a comment from a control
            Removes a comment from a control once its review note is no longer needed.

            >>> await client.delete_comment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', comment_id='1773484200000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_comment_input.DeleteCommentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_comment_output.DeleteCommentOutput"
        ]:
            import capo_assurance._operations.assurance.delete_comment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_comment.async_delete_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteComment")
        )
        input_: capo_assurance.types.delete_comment_input.DeleteCommentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "comment_id": comment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_control(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_control_output.DeleteControlOutput":
        """<p>Deletes a custom control. The operation also removes any associated evaluation metadata (control intents and workflow type).</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a control
            Deletes a custom control from the payments team's draft framework, before it is published, once it no longer applies to the payments-prod assessment.

            >>> await client.delete_control(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1.1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_control_input.DeleteControlInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_control_output.DeleteControlOutput"
        ]:
            import capo_assurance._operations.assurance.delete_control

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_control.async_delete_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteControl")
        )
        input_: capo_assurance.types.delete_control_input.DeleteControlInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_control_group(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_control_group_output.DeleteControlGroupOutput":
        """<p>Deletes a control group. The group must be empty (no child controls) before you delete it.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a control group
            Deletes an empty control group from the payments team's draft custom framework, before it is published, once its controls are no longer planned for payments-prod.

            >>> await client.delete_control_group(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_control_group_input.DeleteControlGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_control_group_output.DeleteControlGroupOutput"
        ]:
            import capo_assurance._operations.assurance.delete_control_group

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_control_group.async_delete_control_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteControlGroup")
        )
        input_: capo_assurance.types.delete_control_group_input.DeleteControlGroupInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }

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
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_environment_output.DeleteEnvironmentOutput":
        """<p>Deletes a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a governance environment
            Deletes the payments team's governance environment once its PCI-DSS assessment is complete.

            >>> await client.delete_environment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_environment_input.DeleteEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_environment_output.DeleteEnvironmentOutput"
        ]:
            import capo_assurance._operations.assurance.delete_environment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_environment.async_delete_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEnvironment")
        )
        input_: capo_assurance.types.delete_environment_input.DeleteEnvironmentInput = {
            "environment_arn": environment_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_environment_connection(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        connection_id: Optional[
            "capo_assurance.types.connection_id.ConnectionId"
        ] = None,
        provider_config: Optional[
            "capo_assurance.types.connection_provider_key.ConnectionProviderKey"
        ] = None,
    ) -> "capo_assurance.types.delete_environment_connection_output.DeleteEnvironmentConnectionOutput":
        """<p>Deletes a connection from a governance environment. Specify the connection in <code>providerConfig</code>. Deleting a connection doesn't delete any evidence.</p> <p>If the connection doesn't exist, the operation succeeds without returning an error.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            connection_id (str, optional): <p>The ID of the GitHub or SharePoint connection to delete, as returned by <code>ListEnvironmentConnections</code>. An Amazon S3 connection has no ID. To delete one, use <code>providerConfig</code>.</p> <p>Specify either <code>connectionId</code> or <code>providerConfig</code>, but not both.</p>
            provider_config (capo_assurance.types.connection_provider_key.ConnectionProviderKey, optional): <p>The connection to delete, identified by the source that it connects to.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an S3 evidence connection
            Removes the Amazon S3 evidence connection from the payments team's governance environment.

            >>> await client.delete_environment_connection(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', provider_config={'s3': {'sourceUri': 's3://payments-prod-evidence/pci-dss/'}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_environment_connection_input.DeleteEnvironmentConnectionInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_environment_connection_output.DeleteEnvironmentConnectionOutput"
        ]:
            import capo_assurance._operations.assurance.delete_environment_connection

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_environment_connection.async_delete_environment_connection(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEnvironmentConnection")
        )
        input_: capo_assurance.types.delete_environment_connection_input.DeleteEnvironmentConnectionInput = {
            "environment_arn": environment_arn
        }
        if connection_id is not None:
            input_["connection_id"] = connection_id
        if provider_config is not None:
            input_["provider_config"] = provider_config

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        evidence_id: str,
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_evidence_output.DeleteEvidenceOutput":
        """<p>Removes an evidence item.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            evidence_id (str): <p>The unique identifier of the evidence item.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an evidence item
            Removes the user access review evidence from the payments-prod project.

            >>> await client.delete_evidence(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', evidence_id='assurance://PCI-DSS-user-access-review.pdf', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_evidence_input.DeleteEvidenceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_evidence_output.DeleteEvidenceOutput"
        ]:
            import capo_assurance._operations.assurance.delete_evidence

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_evidence.async_delete_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEvidence")
        )
        input_: capo_assurance.types.delete_evidence_input.DeleteEvidenceInput = {
            "environment_arn": environment_arn,
            "evidence_id": evidence_id,
            "project": project,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_framework_output.DeleteFrameworkOutput":
        """<p>Deletes a custom framework that you no longer need. You can delete only custom frameworks. Managed frameworks are read-only. Before you delete a framework, you must disable it in every project where it is enabled. Otherwise, you receive a <code>ConflictException</code>.</p> <p>A framework in <code>PENDING</code> status must be empty (no control groups or controls) before you delete it. Otherwise, you receive a <code>ConflictException</code>. When you delete an <code>ACTIVE</code> (published) framework, AWS Assurance also deletes its control groups and controls.</p> <p>In every project, AWS Assurance also deletes your data for this framework version:</p> <ul> <li> <p>Assessments and their results</p> </li> <li> <p>Annotations</p> </li> <li> <p>Tasks, task history, and comments</p> </li> <li> <p>Decisions that mark a control or requirement as not applicable, and their justifications</p> </li> </ul> <p>Consider this data permanently deleted as soon as the operation succeeds. Your evidence remains available, but it is no longer linked to the framework's controls.</p> <p>To keep an assessment report, export it before you disable the framework. First, call <code>StartAssessmentReportExport</code>. Then wait until <code>GetAssessmentReportExport</code> reports <code>COMPLETED</code>. Finally, get the report with <code>GetAssessmentReportContent</code>.</p> <p>The deletion can continue after the operation returns and might take some time. For example, the deletion might take longer while an assessment that uses the framework is still running. Until the deletion completes, creating a framework with the same name and version returns a <code>ConflictException</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a custom framework
            Deletes a published custom PCI-DSS framework that is no longer enabled for any project, together with its control groups and controls.

            >>> await client.delete_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_framework_input.DeleteFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_framework_output.DeleteFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.delete_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_framework.async_delete_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteFramework")
        )
        input_: capo_assurance.types.delete_framework_input.DeleteFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_invitation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        invitee_account_id: "capo_assurance.types.invitee_account_id.InviteeAccountId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_invitation_output.DeleteInvitationOutput":
        """<p>Deletes an invitation or unlinks a connected account for an environment. Call this operation from the environment owner account. This operation is idempotent—deleting an already-removed invitation or connection has no effect.</p> <p>Withdraws a pending invitation or removes an active connection, in any state. After you remove the connection, AWS Assurance no longer evaluates that account.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            invitee_account_id (str): <p>The invited or connected account whose invitation or connection to delete.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an invitation or unlink an account
            Unlinks the payments team's member account from the governance environment after the PCI-DSS assessment concludes.

            >>> await client.delete_invitation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', invitee_account_id='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_invitation_input.DeleteInvitationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_invitation_output.DeleteInvitationOutput"
        ]:
            import capo_assurance._operations.assurance.delete_invitation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_invitation.async_delete_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteInvitation")
        )
        input_: capo_assurance.types.delete_invitation_input.DeleteInvitationInput = {
            "environment_arn": environment_arn,
            "invitee_account_id": invitee_account_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_permission_set_output.DeletePermissionSetOutput":
        """<p>Deletes a permission set.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            permission_set_id (str): <p>The identifier of the permission set.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a permission set
            Deletes the payments auditor permission set after the PCI-DSS assessment is complete.

            >>> await client.delete_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', permission_set_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_permission_set_input.DeletePermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_permission_set_output.DeletePermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.delete_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_permission_set.async_delete_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeletePermissionSet")
        )
        input_: capo_assurance.types.delete_permission_set_input.DeletePermissionSetInput = {
            "environment_arn": environment_arn,
            "permission_set_id": permission_set_id,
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
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.delete_project_output.DeleteProjectOutput":
        """<p>Deletes a project and all its associated resources.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a project
            Deletes the payments-prod project and all of its associated resources after the PCI-DSS assessment is complete.

            >>> await client.delete_project(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.delete_project_input.DeleteProjectInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.delete_project_output.DeleteProjectOutput"
        ]:
            import capo_assurance._operations.assurance.delete_project

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.delete_project.async_delete_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteProject")
        )
        input_: capo_assurance.types.delete_project_input.DeleteProjectInput = {
            "environment_arn": environment_arn,
            "project": project,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def deregister_organization_delegated_admin(
        self,
        *,
        account_id: "capo_assurance.types.aws_account_id.AwsAccountId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.deregister_organization_delegated_admin_output.DeregisterOrganizationDelegatedAdminOutput":
        """<p>Removes the delegated administrator for AWS Assurance from your organization. The account that was the delegated administrator can no longer manage organization-scoped environments. The management account keeps ownership of any resources that the delegated administrator created.</p> <p>Only the management account of the organization can call this operation.</p>

        Args:
            account_id (str): <p>The 12-digit AWS account ID of the delegated administrator to deregister. Must currently be registered as a delegated administrator for AWS Assurance in the caller's organization.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Deregister the delegated administrator
            Removes the delegated administrator for AWS Assurance after the payments team's PCI-DSS assessment is complete, returning administration to the management account.

            >>> await client.deregister_organization_delegated_admin(account_id='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.deregister_organization_delegated_admin_input.DeregisterOrganizationDelegatedAdminInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.deregister_organization_delegated_admin_output.DeregisterOrganizationDelegatedAdminOutput"
        ]:
            import capo_assurance._operations.assurance.deregister_organization_delegated_admin

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.deregister_organization_delegated_admin.async_deregister_organization_delegated_admin(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeregisterOrganizationDelegatedAdmin")
        )
        input_: capo_assurance.types.deregister_organization_delegated_admin_input.DeregisterOrganizationDelegatedAdminInput = {
            "account_id": account_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.disable_framework_output.DisableFrameworkOutput":
        """<p>Disables a previously enabled framework for a specific project.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Disable a framework for a project
            Disables the PCI-DSS framework for the payments-prod project once the assessment is complete, so its controls are no longer evaluated.

            >>> await client.disable_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.disable_framework_input.DisableFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.disable_framework_output.DisableFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.disable_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.disable_framework.async_disable_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableFramework")
        )
        input_: capo_assurance.types.disable_framework_input.DisableFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "project": project,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        framework_version: Optional[
            "capo_assurance.types.framework_version.FrameworkVersion"
        ] = None,
        assessment_mode: Optional[
            "capo_assurance.types.assessment_mode.AssessmentMode"
        ] = None,
    ) -> "capo_assurance.types.enable_framework_output.EnableFrameworkOutput":
        """<p>Enables a compliance framework for a project in a governance environment. AWS Assurance then assesses the project's resources against the framework's controls.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            project (str): <p>The name of the project.</p>
            framework_version (str, optional): <p>The version of the compliance framework.</p>
            assessment_mode (capo_assurance.types.assessment_mode.AssessmentMode, optional): <p>The way that assessments run for the framework. The default is <code>SCHEDULED</code>.</p> <ul> <li> <p> <code>CONTINUOUS</code> – Runs assessments when a relevant change occurs.</p> </li> <li> <p> <code>SCHEDULED</code> – Runs assessments on a recurring schedule.</p> </li> </ul>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Enable a framework for a project
            Enables the PCI-DSS framework for the payments-prod project so its controls are assessed in the governance environment.

            >>> await client.enable_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', project='payments-prod', framework_version='4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.enable_framework_input.EnableFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.enable_framework_output.EnableFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.enable_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.enable_framework.async_enable_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableFramework")
        )
        input_: capo_assurance.types.enable_framework_input.EnableFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "project": project,
        }
        if framework_version is not None:
            input_["framework_version"] = framework_version
        if assessment_mode is not None:
            input_["assessment_mode"] = assessment_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_annotation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        evidence_id: str,
        evidence_version: int,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_annotation_output.GetAnnotationOutput":
        """<p>Retrieves the annotation for a specific piece of evidence.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            assessment_id (str): <p>The identifier of the assessment.</p>
            evidence_id (str): <p>The identifier of the evidence the annotation applies to.</p>
            evidence_version (int): <p>The version number of the evidence the annotation applies to.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an annotation
            Retrieves the reviewer note attached to a specific evidence version while auditing a PCI-DSS control.

            >>> await client.get_annotation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', assessment_id='1773480600000', evidence_id='assurance://PCI-DSS-user-access-review.pdf', evidence_version=1)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_annotation_input.GetAnnotationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_annotation_output.GetAnnotationOutput"
        ]:
            import capo_assurance._operations.assurance.get_annotation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_annotation.async_get_annotation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_annotation_output.GetAnnotationOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_annotation_output

            return capo_assurance.types.get_annotation_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAnnotation", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_annotation_input.GetAnnotationInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "assessment_id": assessment_id,
            "evidence_id": evidence_id,
            "evidence_version": evidence_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_assessment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        project: "capo_assurance.types.project_name.ProjectName",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_assessment_output.GetAssessmentOutput":
        """<p>Retrieves a single assessment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            project (str): <p>The name of the project.</p>
            assessment_id (str): <p>The identifier of the assessment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an assessment
            Retrieves the current status and score of a PCI-DSS assessment in the payments-prod project.

            >>> await client.get_assessment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', project='payments-prod', assessment_id='1773480600000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_assessment_input.GetAssessmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_assessment_output.GetAssessmentOutput"
        ]:
            import capo_assurance._operations.assurance.get_assessment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_assessment.async_get_assessment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_assessment_output.GetAssessmentOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_assessment_output

            return capo_assurance.types.get_assessment_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAssessment", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_assessment_input.GetAssessmentInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "project": project,
            "assessment_id": assessment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_assessment_report_content(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        export_id: "capo_assurance.types.export_id.ExportId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_assessment_report_content_output.GetAssessmentReportContentOutput":
        """<p>Returns an assessment report. The export must have the status <code>COMPLETED</code>.</p> <p>A completed report stays available for at least 12 hours after the export starts. If the report is no longer available, start a new export.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment.</p>
            project (str): <p>The project the export belongs to.</p>
            export_id (str): <p>The identifier of an export that has the status <code>COMPLETED</code>.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get the content of a finished assessment report

            >>> await client.get_assessment_report_content(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', export_id='a3f29c1d4b5e4a7c8d9e1a2b3c4d5e6f', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_assessment_report_content_input.GetAssessmentReportContentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_assessment_report_content_output.GetAssessmentReportContentOutput"
        ]:
            import capo_assurance._operations.assurance.get_assessment_report_content

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_assessment_report_content.async_get_assessment_report_content(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_assessment_report_content_output.GetAssessmentReportContentOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_assessment_report_content_output

            return capo_assurance.types.get_assessment_report_content_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "GetAssessmentReportContent", redact_output=_redact_output
            ),
        )
        input_: capo_assurance.types.get_assessment_report_content_input.GetAssessmentReportContentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "export_id": export_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_assessment_report_export(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        export_id: "capo_assurance.types.export_id.ExportId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_assessment_report_export_output.GetAssessmentReportExportOutput":
        """<p>Gets the status of an assessment report export.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment.</p>
            project (str): <p>The project the export belongs to.</p>
            export_id (str): <p>The identifier of the export.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an assessment report export

            >>> await client.get_assessment_report_export(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', export_id='a3f29c1d4b5e4a7c8d9e1a2b3c4d5e6f', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_assessment_report_export_input.GetAssessmentReportExportInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_assessment_report_export_output.GetAssessmentReportExportOutput"
        ]:
            import capo_assurance._operations.assurance.get_assessment_report_export

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_assessment_report_export.async_get_assessment_report_export(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_assessment_report_export_output.GetAssessmentReportExportOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_assessment_report_export_output

            return capo_assurance.types.get_assessment_report_export_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAssessmentReportExport", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_assessment_report_export_input.GetAssessmentReportExportInput = {
            "environment_arn": environment_arn,
            "project": project,
            "export_id": export_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_chat_messages(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        session_id: "capo_assurance.types.chat_session_id.ChatSessionId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.get_chat_messages_output.GetChatMessagesOutput":
        """<p>Gets messages for a chat session in chronological order.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            session_id (str): <p>The identifier of the chat session.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get chat session messages
            Retrieves the messages in a chat session in chronological order to review a PCI-DSS assessment conversation.

            >>> await client.get_chat_messages(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', session_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_chat_messages_input.GetChatMessagesInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_chat_messages_output.GetChatMessagesOutput"
        ]:
            import capo_assurance._operations.assurance.get_chat_messages

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_chat_messages.async_get_chat_messages(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_chat_messages_output.GetChatMessagesOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_chat_messages_output

            return capo_assurance.types.get_chat_messages_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetChatMessages", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_chat_messages_input.GetChatMessagesInput = {
            "environment_arn": environment_arn,
            "session_id": session_id,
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

    async def iter_get_chat_messages(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        session_id: "capo_assurance.types.chat_session_id.ChatSessionId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.chat_message.ChatMessage]":
        _token = next_token
        while True:
            _response = await self.get_chat_messages(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                session_id=session_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("messages",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_comment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        comment_id: "capo_assurance.types.comment_id.CommentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_comment_output.GetCommentOutput":
        """<p>Retrieves a specific comment by its identifying fields.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            comment_id (str): <p>The unique identifier of the comment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a comment on a control
            Retrieves a single comment on a control in the payments-prod PCI DSS assessment.

            >>> await client.get_comment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', comment_id='1773484200000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_comment_input.GetCommentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_comment_output.GetCommentOutput"
        ]:
            import capo_assurance._operations.assurance.get_comment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_comment.async_get_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_comment_output.GetCommentOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_comment_output

            return capo_assurance.types.get_comment_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetComment", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_comment_input.GetCommentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "comment_id": comment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_control(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        control_id: "capo_assurance.types.control_id.ControlID",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_control_output.GetControlOutput":
        """<p>Retrieves a single leaf control within a framework version, including its title, description, and requirements.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a PCI DSS control
            Retrieves one control from the PCI DSS framework so the payments team can review its requirements before assessing payments-prod.

            >>> await client.get_control(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', control_id='8.2.1', framework_version='4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_control_input.GetControlInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_control_output.GetControlOutput"
        ]:
            import capo_assurance._operations.assurance.get_control

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_control.async_get_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetControl")
        )
        input_: capo_assurance.types.get_control_input.GetControlInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "control_id": control_id,
            "framework_version": framework_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_control_group(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        control_id: "capo_assurance.types.control_id.ControlID",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_control_group_output.GetControlGroupOutput":
        """<p>Retrieves a single control group's own attributes (title, description, status) within a framework version. Use ListControls with the group's controlId to retrieve the leaf controls within it.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a control group
            Retrieves the authentication control group in the PCI DSS framework so the payments team can see its title and description before listing its controls.

            >>> await client.get_control_group(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', control_id='8.', framework_version='4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_control_group_input.GetControlGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_control_group_output.GetControlGroupOutput"
        ]:
            import capo_assurance._operations.assurance.get_control_group

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_control_group.async_get_control_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetControlGroup")
        )
        input_: capo_assurance.types.get_control_group_input.GetControlGroupInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "control_id": control_id,
            "framework_version": framework_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_control_status(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_control_status_output.GetControlStatusOutput":
        """<p>Retrieves the effective compliance status of a control in a project. The status combines the most recent assessment of the control with the not-applicable decisions that you declare on the control or its requirements. The framework version must be enabled in the project.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The identifier of the control. The control must exist in the framework version.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_control_status_input.GetControlStatusInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_control_status_output.GetControlStatusOutput"
        ]:
            import capo_assurance._operations.assurance.get_control_status

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_control_status.async_get_control_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_control_status_output.GetControlStatusOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_control_status_output

            return capo_assurance.types.get_control_status_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetControlStatus", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_control_status_input.GetControlStatusInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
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
        *,
        lookup: "capo_assurance.types.environment_lookup.EnvironmentLookup",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_environment_output.GetEnvironmentOutput":
        """<p>Retrieves a governance environment by ARN or domain. Provide exactly one of <code>environmentArn</code> or <code>domain</code>.</p>

        Args:
            lookup (capo_assurance.types.environment_lookup.EnvironmentLookup): <p>The lookup criteria used to resolve the item.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a governance environment
            Retrieves the payments team's governance environment by ARN to review its PCI-DSS assessment configuration.

            >>> await client.get_environment(lookup={'environmentArn': 'arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_environment_input.GetEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_environment_output.GetEnvironmentOutput"
        ]:
            import capo_assurance._operations.assurance.get_environment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_environment.async_get_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetEnvironment")
        )
        input_: capo_assurance.types.get_environment_input.GetEnvironmentInput = {
            "lookup": lookup
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        evidence_id: str,
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        evidence_version: Optional[int] = None,
    ) -> "capo_assurance.types.get_evidence_output.GetEvidenceOutput":
        """<p>Retrieves metadata for an evidence item.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            evidence_id (str): <p>The unique identifier of the evidence item.</p>
            evidence_version (int, optional): <p>Specifies the version. Omit to get the latest version.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get evidence metadata
            Retrieves metadata for the user access review evidence in the payments-prod project.

            >>> await client.get_evidence(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', evidence_id='assurance://PCI-DSS-user-access-review.pdf', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_evidence_input.GetEvidenceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_evidence_output.GetEvidenceOutput"
        ]:
            import capo_assurance._operations.assurance.get_evidence

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_evidence.async_get_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_evidence_output.GetEvidenceOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_evidence_output

            return capo_assurance.types.get_evidence_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetEvidence", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_evidence_input.GetEvidenceInput = {
            "environment_arn": environment_arn,
            "evidence_id": evidence_id,
            "project": project,
        }
        if evidence_version is not None:
            input_["evidence_version"] = evidence_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_evidence_content(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        evidence_id: str,
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        evidence_version: Optional[int] = None,
    ) -> "capo_assurance.types.get_evidence_content_output.GetEvidenceContentOutput":
        """<p>Returns the content of an evidence item.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            evidence_id (str): <p>The unique identifier of the evidence item.</p>
            evidence_version (int, optional): <p>The version of the evidence to get. To get the latest version, omit this parameter.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.integrity_exception.IntegrityException: <p>The evidence item failed integrity verification. The evidence content might have been modified or the version might no longer be available. Verify the evidence item and try your request again.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get evidence content
            Gets the file content of the user access review evidence for offline review.

            >>> await client.get_evidence_content(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', evidence_id='assurance://PCI-DSS-user-access-review.pdf', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_evidence_content_input.GetEvidenceContentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_evidence_content_output.GetEvidenceContentOutput"
        ]:
            import capo_assurance._operations.assurance.get_evidence_content

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_evidence_content.async_get_evidence_content(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_evidence_content_output.GetEvidenceContentOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_evidence_content_output

            return capo_assurance.types.get_evidence_content_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetEvidenceContent", redact_output=_redact_output),
        )
        input_: capo_assurance.types.get_evidence_content_input.GetEvidenceContentInput = {
            "environment_arn": environment_arn,
            "evidence_id": evidence_id,
            "project": project,
        }
        if evidence_version is not None:
            input_["evidence_version"] = evidence_version

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_framework(
        self,
        *,
        framework: "capo_assurance.types.framework_name.FrameworkName",
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_framework_output.GetFrameworkOutput":
        """<p>Retrieves a framework resource by type and key fields.</p>

        Args:
            framework (str): <p>The framework name.</p>
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework_version (str): <p>The framework version.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a framework
            Retrieves a custom PCI-DSS framework by name and version so an auditor can review its details.

            >>> await client.get_framework(framework='payments-pci-dss', environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework_version='1.0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_framework_input.GetFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_framework_output.GetFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.get_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_framework.async_get_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFramework")
        )
        input_: capo_assurance.types.get_framework_input.GetFrameworkInput = {
            "framework": framework,
            "environment_arn": environment_arn,
            "framework_version": framework_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_invitation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        invitee_account_id: Optional[
            "capo_assurance.types.invitee_account_id.InviteeAccountId"
        ] = None,
    ) -> "capo_assurance.types.get_invitation_output.GetInvitationOutput":
        """<p>Retrieves a single invitation, identified by <code>environmentArn</code> and <code>inviteeAccountId</code>. You can call this operation from the account that owns the environment or from the invited account.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment the invitation is for.</p>
            invitee_account_id (str, optional): <p>The AWS account ID of the invited account. Supply this value when you are the environment owner reading a specific invitee's invitation. Omit it when you are the invited account reading your own invitation for the environment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Retrieve an invitation
            Retrieves the invitation extended to the payments team's member account for the governance environment running the PCI-DSS assessment.

            >>> await client.get_invitation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', invitee_account_id='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_invitation_input.GetInvitationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_invitation_output.GetInvitationOutput"
        ]:
            import capo_assurance._operations.assurance.get_invitation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_invitation.async_get_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetInvitation")
        )
        input_: capo_assurance.types.get_invitation_input.GetInvitationInput = {
            "environment_arn": environment_arn
        }
        if invitee_account_id is not None:
            input_["invitee_account_id"] = invitee_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_permission_set_output.GetPermissionSetOutput":
        """<p>Retrieves a permission set by ID.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            permission_set_id (str): <p>The identifier of the permission set.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a permission set
            Retrieves the payments auditor permission set to confirm the permissions it grants before assigning it.

            >>> await client.get_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', permission_set_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_permission_set_input.GetPermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_permission_set_output.GetPermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.get_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_permission_set.async_get_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPermissionSet")
        )
        input_: capo_assurance.types.get_permission_set_input.GetPermissionSetInput = {
            "environment_arn": environment_arn,
            "permission_set_id": permission_set_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_project(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_project_output.GetProjectOutput":
        """<p>Retrieves a project and all its associated resources.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a project
            Retrieves the payments-prod project with its resource filters.

            >>> await client.get_project(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_project_input.GetProjectInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_project_output.GetProjectOutput"
        ]:
            import capo_assurance._operations.assurance.get_project

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_project.async_get_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetProject")
        )
        input_: capo_assurance.types.get_project_input.GetProjectInput = {
            "environment_arn": environment_arn,
            "project": project,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_resource_activities_query_results(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        query_id: "capo_assurance.types.resource_activities_query_id.ResourceActivitiesQueryId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
    ) -> "capo_assurance.types.get_resource_activities_query_results_output.GetResourceActivitiesQueryResultsOutput":
        """<p>Gets the status of a query that <code>StartResourceActivitiesQuery</code> started, and one page of its results. To get the next page, pass the <code>nextToken</code> value from the response in your next request.</p> <p>Call this operation until <code>status</code> is <code>COMPLETE</code>, <code>FAILED</code>, or <code>EXPIRED</code>. The response includes results and a pagination token only when <code>status</code> is <code>COMPLETE</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment that the query ran in.</p>
            project (str): <p>The project that the query ran in.</p>
            query_id (str): <p>The ID of the query, as returned by <code>StartResourceActivitiesQuery</code>.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request for the same <code>queryId</code>. Use it to retrieve the next page of results.</p>
            max_results (int, optional): <p>The maximum number of results to return on one page. The default is 50. If more results are available, use the <code>nextToken</code> value from the response to get the next page.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_resource_activities_query_results_input.GetResourceActivitiesQueryResultsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_resource_activities_query_results_output.GetResourceActivitiesQueryResultsOutput"
        ]:
            import capo_assurance._operations.assurance.get_resource_activities_query_results

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_resource_activities_query_results.async_get_resource_activities_query_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetResourceActivitiesQueryResults")
        )
        input_: capo_assurance.types.get_resource_activities_query_results_input.GetResourceActivitiesQueryResultsInput = {
            "environment_arn": environment_arn,
            "project": project,
            "query_id": query_id,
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

    async def iter_get_resource_activities_query_results(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        query_id: "capo_assurance.types.resource_activities_query_id.ResourceActivitiesQueryId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_assurance.types.resource_activities_entry.ResourceActivitiesEntry]":
        _token = next_token
        while True:
            _response = await self.get_resource_activities_query_results(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                query_id=query_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("entries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_task(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        task_id: "capo_assurance.types.task_id.TaskId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.get_task_output.GetTaskOutput":
        """<p>Retrieves a specific task by its identifying fields.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            task_id (str): <p>The identifier of the task.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a task
            Retrieves the unique-user-ID task and its current status for the payments-prod PCI-DSS assessment.

            >>> await client.get_task(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', task_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE66666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.get_task_input.GetTaskInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.get_task_output.GetTaskOutput"
        ]:
            import capo_assurance._operations.assurance.get_task

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.get_task.async_get_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.get_task_output.GetTaskOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.get_task_output

            return capo_assurance.types.get_task_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetTask", redact_output=_redact_output)
        )
        input_: capo_assurance.types.get_task_input.GetTaskInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "task_id": task_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_assessment_annotations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_assessment_annotations_output.ListAssessmentAnnotationsOutput":
        """<p>Lists the annotations on one assessment, paginated.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The project the assessment belongs to.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            assessment_id (str): <p>The assessment whose annotations are listed.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List annotations for an assessment
            Lists every reviewer note recorded for a control in the payments-prod PCI-DSS assessment.

            >>> await client.list_assessment_annotations(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', assessment_id='1773480600000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_assessment_annotations_input.ListAssessmentAnnotationsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_assessment_annotations_output.ListAssessmentAnnotationsOutput"
        ]:
            import capo_assurance._operations.assurance.list_assessment_annotations

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_assessment_annotations.async_list_assessment_annotations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssessmentAnnotations")
        )
        input_: capo_assurance.types.list_assessment_annotations_input.ListAssessmentAnnotationsInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "assessment_id": assessment_id,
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

    async def iter_list_assessment_annotations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.annotation_summary.AnnotationSummary]":
        _token = next_token
        while True:
            _response = await self.list_assessment_annotations(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                assessment_id=assessment_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("annotations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_assessment_journal_records(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
    ) -> "capo_assurance.types.list_assessment_journal_records_output.ListAssessmentJournalRecordsOutput":
        """<p>Lists assessment journal records, paginated.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            assessment_id (str): <p>The identifier of the assessment.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List assessment journal records
            Lists the audit journal records produced during a PCI-DSS assessment run so an auditor can review each phase of the evaluation for the payments-prod project.

            >>> await client.list_assessment_journal_records(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', assessment_id='1773480600000')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_assessment_journal_records_input.ListAssessmentJournalRecordsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_assessment_journal_records_output.ListAssessmentJournalRecordsOutput"
        ]:
            import capo_assurance._operations.assurance.list_assessment_journal_records

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_assessment_journal_records.async_list_assessment_journal_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssessmentJournalRecords")
        )
        input_: capo_assurance.types.list_assessment_journal_records_input.ListAssessmentJournalRecordsInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "assessment_id": assessment_id,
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

    async def iter_list_assessment_journal_records(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        assessment_id: "capo_assurance.types.assessment_id.AssessmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_assurance.types.assessment_journal_record.AssessmentJournalRecord]":
        _token = next_token
        while True:
            _response = await self.list_assessment_journal_records(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                assessment_id=assessment_id,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("records",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_assessment_outcomes(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        control_id: Optional["capo_assurance.types.control_id.ControlID"] = None,
        resource_identifier: Optional[
            "capo_assurance.types.resource_identifier.ResourceIdentifier"
        ] = None,
        aggregation_level: Optional[
            "capo_assurance.types.aggregation_level.AggregationLevel"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        period: Optional[
            "capo_assurance.types.assessment_outcome_period.AssessmentOutcomePeriod"
        ] = None,
        statistic: Optional[
            "capo_assurance.types.assessment_outcome_stat.AssessmentOutcomeStat"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_assessment_outcomes_output.ListAssessmentOutcomesOutput":
        """<p>Returns the compliance score of a framework in a project over a time range. You can narrow the score to one control, one resource, or one control on one resource. You can also get one score per control for a resource.</p> <p>The operation returns either the current score or a history of scores, depending on whether you specify a time range.</p> <ul> <li> <p>Current score. If you don't specify <code>startTime</code> or <code>endTime</code>, and you use the default <code>LAST</code> statistic, the operation returns the most recent score as a single data point. Its <code>timestamp</code> is the time of the assessment that produced the score. This option isn't available when you get one score per control.</p> </li> <li> <p>History. If you specify <code>startTime</code>, <code>endTime</code>, or both, or you specify the <code>MAX</code>, <code>MIN</code>, or <code>AVG</code> statistic, the operation divides the time range into buckets of one hour or one day (set by <code>period</code>). It returns one data point for each bucket that has a score, newest first. Buckets with no score are left out, so match each data point to its bucket by <code>timestamp</code>.</p> </li> </ul> <p>Specify times in UTC. The time range includes <code>startTime</code> and excludes <code>endTime</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment.</p>
            project (str): <p>The project the request is scoped to.</p>
            framework (str): <p>The name of the framework.</p>
            framework_version (str): <p>The version of the framework.</p>
            control_id (str, optional): <p>Narrows the series to one control's score over time. Omit for the whole framework's score over time.</p>
            resource_identifier (str, optional): <p>Use this parameter to narrow the series to one resource. Specify the resource identifier that <code>ListDiscoveredResources</code> returns, which is its ARN if one exists, or its AWS Config resource type and resource ID (separated by a slash) otherwise. If you omit this parameter, the series reports the score for the whole project.</p>
            aggregation_level (capo_assurance.types.aggregation_level.AggregationLevel, optional): <p>The level of the scores in each point. Specify one of the following values:</p> <ul> <li> <p> <code>FRAMEWORK</code> – One score for the framework. This is the default.</p> </li> <li> <p> <code>CONTROL</code> – One score for each control that has a score in the bucket. The controls can differ from one point to the next. Specify a window with <code>startTime</code> and <code>endTime</code>, or use the <code>MAX</code>, <code>MIN</code>, or <code>AVG</code> statistic.</p> </li> </ul> <p>You can specify this parameter only together with <code>resourceIdentifier</code>, and not together with <code>controlId</code>.</p>
            start_time (datetime.datetime, optional): <p>The start of the window, inclusive, in UTC. The default is 7 days before <code>endTime</code>. To get the most recent score instead of a series, omit both <code>startTime</code> and <code>endTime</code>.</p>
            end_time (datetime.datetime, optional): <p>The end of the window, exclusive, in UTC. The default is the time of the request. <code>endTime</code> must be later than <code>startTime</code>. To get the most recent score instead of a series, omit both <code>startTime</code> and <code>endTime</code>.</p>
            period (capo_assurance.types.assessment_outcome_period.AssessmentOutcomePeriod, optional): <p>The width of each time bucket. Valid values are <code>ONE_HOUR</code> and <code>ONE_DAY</code>. The default is <code>ONE_DAY</code>. This parameter has no effect when the response is the most recent score.</p>
            statistic (capo_assurance.types.assessment_outcome_stat.AssessmentOutcomeStat, optional): <p>How AWS Assurance combines the scores of the assessments in a bucket. Specify one of the following values:</p> <ul> <li> <p> <code>LAST</code> – The score of the most recent assessment in the bucket. If that assessment has no score, the bucket is left out. This is the default.</p> </li> <li> <p> <code>MAX</code> – The highest score in the bucket.</p> </li> <li> <p> <code>MIN</code> – The lowest score in the bucket.</p> </li> <li> <p> <code>AVG</code> – The average score in the bucket. Each assessment counts once, so assessments that run more often carry more weight.</p> </li> </ul> <p>At <code>CONTROL</code> aggregation, the statistic is applied to each control separately.</p>
            max_results (int, optional): <p>The maximum number of points to return on one page. If you omit it, the operation uses its default page size.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Daily score history for one control on one S3 bucket
            Lists how a PCI DSS control has scored a payments bucket day by day, so the team can see whether a remediation took effect.

            >>> await client.list_assessment_outcomes(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', resource_identifier='arn:aws:s3:::payments-prod-transaction-logs', start_time='2026-03-12T00:00:00Z', end_time='2026-03-15T00:00:00Z', period='ONE_DAY', statistic='LAST')
            The current score for a project, with no window named
            Reads the score the most recent assessment produced, for a dashboard tile that shows where the project stands now.

            >>> await client.list_assessment_outcomes(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_assessment_outcomes_input.ListAssessmentOutcomesInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_assessment_outcomes_output.ListAssessmentOutcomesOutput"
        ]:
            import capo_assurance._operations.assurance.list_assessment_outcomes

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_assessment_outcomes.async_list_assessment_outcomes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssessmentOutcomes")
        )
        input_: capo_assurance.types.list_assessment_outcomes_input.ListAssessmentOutcomesInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
        }
        if control_id is not None:
            input_["control_id"] = control_id
        if resource_identifier is not None:
            input_["resource_identifier"] = resource_identifier
        if aggregation_level is not None:
            input_["aggregation_level"] = aggregation_level
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
        if period is not None:
            input_["period"] = period
        if statistic is not None:
            input_["statistic"] = statistic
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

    async def iter_list_assessment_outcomes(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        control_id: Optional["capo_assurance.types.control_id.ControlID"] = None,
        resource_identifier: Optional[
            "capo_assurance.types.resource_identifier.ResourceIdentifier"
        ] = None,
        aggregation_level: Optional[
            "capo_assurance.types.aggregation_level.AggregationLevel"
        ] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        period: Optional[
            "capo_assurance.types.assessment_outcome_period.AssessmentOutcomePeriod"
        ] = None,
        statistic: Optional[
            "capo_assurance.types.assessment_outcome_stat.AssessmentOutcomeStat"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.assessment_outcome_data_point.AssessmentOutcomeDataPoint]":
        _token = next_token
        while True:
            _response = await self.list_assessment_outcomes(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                resource_identifier=resource_identifier,
                aggregation_level=aggregation_level,
                start_time=start_time,
                end_time=end_time,
                period=period,
                statistic=statistic,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assessment_outcomes",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_assessments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.assessment_filter_list.AssessmentFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_assessments_output.ListAssessmentsOutput":
        """<p>Lists assessments, paginated.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The project to list assessments for. Each request is scoped to one project.</p>
            filters (list[capo_assurance.types.assessment_filter.AssessmentFilter], optional): <p>The response filter criteria. Optional. See <code>AssessmentFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every assessment in the project.</p> <p>Each criterion is matched against response attributes for exact equality. Criteria are independent, so <code>control-id</code> is valid without <code>framework</code>.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List assessments for a project
            Lists the PCI-DSS assessments recorded for the payments-prod project.

            >>> await client.list_assessments(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_assessments_input.ListAssessmentsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_assessments_output.ListAssessmentsOutput"
        ]:
            import capo_assurance._operations.assurance.list_assessments

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_assessments.async_list_assessments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListAssessments")
        )
        input_: capo_assurance.types.list_assessments_input.ListAssessmentsInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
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

    async def iter_list_assessments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.assessment_filter_list.AssessmentFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.assessment_summary.AssessmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_assessments(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assessments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_chat_sessions(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_chat_sessions_output.ListChatSessionsOutput":
        """<p>Lists chat sessions for you in a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List chat sessions
            Lists the caller's chat sessions with the AWS Assurance agent in a governance environment.

            >>> await client.list_chat_sessions(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_chat_sessions_input.ListChatSessionsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_chat_sessions_output.ListChatSessionsOutput"
        ]:
            import capo_assurance._operations.assurance.list_chat_sessions

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_chat_sessions.async_list_chat_sessions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListChatSessions")
        )
        input_: capo_assurance.types.list_chat_sessions_input.ListChatSessionsInput = {
            "environment_arn": environment_arn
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

    async def iter_list_chat_sessions(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.chat_session_summary.ChatSessionSummary]":
        _token = next_token
        while True:
            _response = await self.list_chat_sessions(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("sessions",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_comments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.comment_filter_list.CommentFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_comments_output.ListCommentsOutput":
        """<p>Lists the comments on a specific control, optionally narrowed to a task.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            filters (list[capo_assurance.types.comment_filter.CommentFilter], optional): <p>The response filter criteria. Optional. See <code>CommentFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every comment in the control.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List comments on a control
            Lists the comments on a control, narrowed to a specific task in the PCI DSS assessment.

            >>> await client.list_comments(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', filters=[{'name': 'task-id', 'values': ['a1b2c3d4-5678-90ab-cdef-EXAMPLE66666']}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_comments_input.ListCommentsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_comments_output.ListCommentsOutput"
        ]:
            import capo_assurance._operations.assurance.list_comments

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_comments.async_list_comments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListComments")
        )
        input_: capo_assurance.types.list_comments_input.ListCommentsInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }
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

    async def iter_list_comments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.comment_filter_list.CommentFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.comment_summary.CommentSummary]":
        _token = next_token
        while True:
            _response = await self.list_comments(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("comments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_connection_items(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        connection_id: Optional[
            "capo_assurance.types.connection_id.ConnectionId"
        ] = None,
        provider_config: Optional[
            "capo_assurance.types.connection_provider_key.ConnectionProviderKey"
        ] = None,
        parent_id: Optional[
            "capo_assurance.types.connection_item_id.ConnectionItemId"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_connection_items_output.ListConnectionItemsOutput":
        """<p>Lists the items that a connection can access, one level at a time, to help you find a document without knowing its URL. The list contains only items that the connection is authorized to access. If more results are available, the response includes <code>nextToken</code>. To get the next page, call this operation again with that token.</p> <p>To list the top level, omit <code>parentId</code>. To list the contents of an item, such as a repository, site, library, or folder, specify its <code>id</code>. You can't list the contents of a <code>FILE</code>.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            connection_id (str, optional): <p>The ID of the GitHub or SharePoint connection to browse, as returned by <code>ListEnvironmentConnections</code>. An Amazon S3 connection has no ID. To browse one, use <code>providerConfig</code>.</p> <p>Specify either <code>connectionId</code> or <code>providerConfig</code>, but not both.</p>
            provider_config (capo_assurance.types.connection_provider_key.ConnectionProviderKey, optional): <p>The connection to browse, identified by what it connects to.</p>
            parent_id (str, optional): <p>The ID of the item whose contents you want to list. To list the top level, omit this parameter.</p>
            max_results (int, optional): <p>The maximum number of items to return on one page. If you omit it, the operation uses its default page size.</p>
            next_token (str, optional): <p>The token for the next page of results, from a previous response.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Browse an S3 connection
            Lists the prefixes and objects at the top of an S3 connection, named by its source URI.

            >>> await client.list_connection_items(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', provider_config={'s3': {'sourceUri': 's3://payments-prod-evidence/pci-dss/'}})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_connection_items_input.ListConnectionItemsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_connection_items_output.ListConnectionItemsOutput"
        ]:
            import capo_assurance._operations.assurance.list_connection_items

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_connection_items.async_list_connection_items(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.list_connection_items_input.ListConnectionItemsInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.list_connection_items_input

            return capo_assurance.types.list_connection_items_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_assurance.types.list_connection_items_output.ListConnectionItemsOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.list_connection_items_output

            return capo_assurance.types.list_connection_items_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "ListConnectionItems",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_assurance.types.list_connection_items_input.ListConnectionItemsInput = {
            "environment_arn": environment_arn
        }
        if connection_id is not None:
            input_["connection_id"] = connection_id
        if provider_config is not None:
            input_["provider_config"] = provider_config
        if parent_id is not None:
            input_["parent_id"] = parent_id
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

    async def iter_list_connection_items(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        connection_id: Optional[
            "capo_assurance.types.connection_id.ConnectionId"
        ] = None,
        provider_config: Optional[
            "capo_assurance.types.connection_provider_key.ConnectionProviderKey"
        ] = None,
        parent_id: Optional[
            "capo_assurance.types.connection_item_id.ConnectionItemId"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.connection_item.ConnectionItem]":
        _token = next_token
        while True:
            _response = await self.list_connection_items(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                connection_id=connection_id,
                provider_config=provider_config,
                parent_id=parent_id,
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

    async def list_control_groups(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_control_groups_output.ListControlGroupsOutput":
        """<p>Lists the control groups in a framework version. Each entry is a summary without the group's child controls. To get the controls in a group, call <code>ListControls</code> with the group's <code>controlId</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List control groups in a framework
            Lists the top-level control groups in the PCI DSS framework so the payments team can navigate the framework while scoping its payments-prod assessment.

            >>> await client.list_control_groups(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_control_groups_input.ListControlGroupsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_control_groups_output.ListControlGroupsOutput"
        ]:
            import capo_assurance._operations.assurance.list_control_groups

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_control_groups.async_list_control_groups(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListControlGroups")
        )
        input_: capo_assurance.types.list_control_groups_input.ListControlGroupsInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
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

    async def iter_list_control_groups(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "AsyncIterator[capo_assurance.types.control_group_summary.ControlGroupSummary]"
    ):
        _token = next_token
        while True:
            _response = await self.list_control_groups(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                framework=framework,
                framework_version=framework_version,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("control_groups",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_control_resources(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> (
        "capo_assurance.types.list_control_resources_output.ListControlResourcesOutput"
    ):
        """<p>Lists the resources that are in scope for the automated evaluation of a control. If no resource types apply to the control, the list is empty.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The identifier of the control.</p>
            project (str, optional): <p>Optional project scope. When provided, only resources that match the project's resource filters are considered. When omitted, all of the environment's resources are considered.</p>
            max_results (int, optional): <p>The maximum number of results to return on one page. The default is 50. If more results are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List resources in scope for a control
            Lists the resources discovered for the payments-prod project that a PCI DSS control is evaluated against during an automated scan.

            >>> await client.list_control_resources(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_control_resources_input.ListControlResourcesInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_control_resources_output.ListControlResourcesOutput"
        ]:
            import capo_assurance._operations.assurance.list_control_resources

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_control_resources.async_list_control_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListControlResources")
        )
        input_: capo_assurance.types.list_control_resources_input.ListControlResourcesInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }
        if project is not None:
            input_["project"] = project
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

    async def iter_list_control_resources(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.discovered_resource.DiscoveredResource]":
        _token = next_token
        while True:
            _response = await self.list_control_resources(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                project=project,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("resources",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_controls(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_group_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_controls_output.ListControlsOutput":
        """<p>Lists the leaf controls within a single control group in a framework version. Supports pagination through maxResults and nextToken.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_group_id (str): <p>The control group whose controls the operation returns.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List controls in a group
            Lists the leaf controls in the authentication group of the PCI DSS framework so the payments team can select which controls apply to payments-prod.

            >>> await client.list_controls(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4', control_group_id='8.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_controls_input.ListControlsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_controls_output.ListControlsOutput"
        ]:
            import capo_assurance._operations.assurance.list_controls

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_controls.async_list_controls(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListControls")
        )
        input_: capo_assurance.types.list_controls_input.ListControlsInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_group_id": control_group_id,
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

    async def iter_list_controls(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_group_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.control_summary.ControlSummary]":
        _token = next_token
        while True:
            _response = await self.list_controls(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                framework=framework,
                framework_version=framework_version,
                control_group_id=control_group_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("controls",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_discovered_resources(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        account_id: Optional["capo_assurance.types.aws_account_id.AwsAccountId"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_discovered_resources_output.ListDiscoveredResourcesOutput":
        """<p>Lists the resources that are in scope for an environment or project. Results are paginated. If more results are available, use the <code>nextToken</code> value returned in the response to retrieve the next page.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str, optional): <p>The name of the project.</p>
            account_id (str, optional): <p>The AWS account whose resources the operation returns. When set, the operation returns only resources owned by this account.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List discovered resources
            Lists the resources found in the payments-prod project so the team can confirm PCI-DSS assessment scope.

            >>> await client.list_discovered_resources(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_discovered_resources_input.ListDiscoveredResourcesInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_discovered_resources_output.ListDiscoveredResourcesOutput"
        ]:
            import capo_assurance._operations.assurance.list_discovered_resources

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_discovered_resources.async_list_discovered_resources(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListDiscoveredResources")
        )
        input_: capo_assurance.types.list_discovered_resources_input.ListDiscoveredResourcesInput = {
            "environment_arn": environment_arn
        }
        if project is not None:
            input_["project"] = project
        if account_id is not None:
            input_["account_id"] = account_id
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

    async def iter_list_discovered_resources(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        account_id: Optional["capo_assurance.types.aws_account_id.AwsAccountId"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.discovered_resource.DiscoveredResource]":
        _token = next_token
        while True:
            _response = await self.list_discovered_resources(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("resource_identifiers",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_enabled_frameworks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        filters: Optional[
            "capo_assurance.types.enabled_framework_filter_list.EnabledFrameworkFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_enabled_frameworks_output.ListEnabledFrameworksOutput":
        """<p>Lists the frameworks enabled in a governance environment, optionally narrowed by <code>filters</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str, optional): <p>The project to list enabled frameworks for. Each request is scoped to one project.</p>
            filters (list[capo_assurance.types.enabled_framework_filter.EnabledFrameworkFilter], optional): <p>The response filter criteria. Optional. See <code>EnabledFrameworkFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every enabled framework in the environment.</p> <p>A criterion whose value matches nothing returns an empty page.</p> <p>When you supply a single-valued <code>project</code> criterion alongside the <code>project</code> parameter, both values must match. If they differ, the response is empty.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List enabled frameworks for a project
            Lists the frameworks enabled for the payments-prod project to confirm PCI-DSS is active before starting an assessment.

            >>> await client.list_enabled_frameworks(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_enabled_frameworks_input.ListEnabledFrameworksInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_enabled_frameworks_output.ListEnabledFrameworksOutput"
        ]:
            import capo_assurance._operations.assurance.list_enabled_frameworks

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_enabled_frameworks.async_list_enabled_frameworks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnabledFrameworks")
        )
        input_: capo_assurance.types.list_enabled_frameworks_input.ListEnabledFrameworksInput = {
            "environment_arn": environment_arn
        }
        if project is not None:
            input_["project"] = project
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

    async def iter_list_enabled_frameworks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        project: Optional["capo_assurance.types.project_name.ProjectName"] = None,
        filters: Optional[
            "capo_assurance.types.enabled_framework_filter_list.EnabledFrameworkFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.enabled_framework_summary.EnabledFrameworkSummary]":
        _token = next_token
        while True:
            _response = await self.list_enabled_frameworks(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("enabled_frameworks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_environment_connections(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.connection_filter_list.ConnectionFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_environment_connections_output.ListEnvironmentConnectionsOutput":
        """<p>Lists the connections for a governance environment. To return only some connections, specify <code>filters</code>.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            filters (list[capo_assurance.types.connection_filter.ConnectionFilter], optional): <p>The criteria to filter connections by. Criteria for different attributes are combined with AND, and values within one criterion are combined with OR. If you omit this parameter, the response includes every connection in the environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List all connections
            Lists all connections configured for the payments team's governance environment.

            >>> await client.list_environment_connections(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
            List S3 connections only
            Lists only Amazon S3 connections by filtering on connection-type.

            >>> await client.list_environment_connections(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', filters=[{'name': 'connection-type', 'values': ['s3']}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_environment_connections_input.ListEnvironmentConnectionsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_environment_connections_output.ListEnvironmentConnectionsOutput"
        ]:
            import capo_assurance._operations.assurance.list_environment_connections

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_environment_connections.async_list_environment_connections(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnvironmentConnections")
        )
        input_: capo_assurance.types.list_environment_connections_input.ListEnvironmentConnectionsInput = {
            "environment_arn": environment_arn
        }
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

    async def iter_list_environment_connections(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.connection_filter_list.ConnectionFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.environment_connection_summary.EnvironmentConnectionSummary]":
        _token = next_token
        while True:
            _response = await self.list_environment_connections(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                filters=filters,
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

    async def list_environments(
        self,
        *,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_environments_output.ListEnvironmentsOutput":
        """<p>Lists your governance environments. If more results are available, the response includes a <code>nextToken</code> value. To get the next page, pass that value in your next request.</p>

        Args:
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List governance environments
            Lists the governance environments in the account so the payments team can find the one hosting its PCI-DSS assessment.

            >>> await client.list_environments(max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_environments_input.ListEnvironmentsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_environments_output.ListEnvironmentsOutput"
        ]:
            import capo_assurance._operations.assurance.list_environments

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_environments.async_list_environments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEnvironments")
        )
        input_: capo_assurance.types.list_environments_input.ListEnvironmentsInput = {}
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

    async def iter_list_environments(
        self,
        *,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.environment_summary.EnvironmentSummary]":
        _token = next_token
        while True:
            _response = await self.list_environments(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("environments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional[
            "capo_assurance.types.evidence_filter_list.EvidenceFilterList"
        ] = None,
    ) -> "capo_assurance.types.list_evidence_output.ListEvidenceOutput":
        """<p>Lists evidence items (paginated).</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>
            project (str): <p>The project to list evidence for. Each request is scoped to one project.</p>
            filters (list[capo_assurance.types.evidence_filter.EvidenceFilter], optional): <p>The response filter criteria. Optional. See <code>EvidenceFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every evidence item in scope.</p> <p>The <code>framework</code>, <code>framework-version</code>, and <code>control-id</code> filters match an evidence item when one of its linked controls matches all of them.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List evidence for a project
            Lists the valid evidence items collected for the payments-prod PCI-DSS assessment.

            >>> await client.list_evidence(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', filters=[{'name': 'status', 'values': ['VALID']}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_evidence_input.ListEvidenceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_evidence_output.ListEvidenceOutput"
        ]:
            import capo_assurance._operations.assurance.list_evidence

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_evidence.async_list_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.list_evidence_output.ListEvidenceOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.list_evidence_output

            return capo_assurance.types.list_evidence_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListEvidence", redact_output=_redact_output),
        )
        input_: capo_assurance.types.list_evidence_input.ListEvidenceInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
        if max_results is not None:
            input_["max_results"] = max_results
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

    async def iter_list_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
        filters: Optional[
            "capo_assurance.types.evidence_filter_list.EvidenceFilterList"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.evidence_summary.EvidenceSummary]":
        _token = next_token
        while True:
            _response = await self.list_evidence(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
                project=project,
                filters=filters,
            )
            _page = _resolve_path(_response, ("evidence",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_evidence_annotations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        evidence_id: str,
        evidence_version: int,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_evidence_annotations_output.ListEvidenceAnnotationsOutput":
        """<p>Lists the annotations on one version of a piece of evidence within a project, paginated.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The project scope for the annotation list. Each request is scoped to one project.</p>
            evidence_id (str): <p>The identifier of the evidence whose annotations are listed.</p>
            evidence_version (int): <p>The version number of the evidence whose annotations are listed. Required. The operation returns annotations for exactly one version. To retrieve annotations across all versions, call <code>ListEvidence</code> to get the available versions, then call this operation once for each version.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List annotations for an evidence version
            Lists the reviewer notes attached to one version of an evidence item during a PCI-DSS review.

            >>> await client.list_evidence_annotations(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', evidence_id='assurance://PCI-DSS-user-access-review.pdf', evidence_version=1)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_evidence_annotations_input.ListEvidenceAnnotationsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_evidence_annotations_output.ListEvidenceAnnotationsOutput"
        ]:
            import capo_assurance._operations.assurance.list_evidence_annotations

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_evidence_annotations.async_list_evidence_annotations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListEvidenceAnnotations")
        )
        input_: capo_assurance.types.list_evidence_annotations_input.ListEvidenceAnnotationsInput = {
            "environment_arn": environment_arn,
            "project": project,
            "evidence_id": evidence_id,
            "evidence_version": evidence_version,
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

    async def iter_list_evidence_annotations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        evidence_id: str,
        evidence_version: int,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.annotation_summary.AnnotationSummary]":
        _token = next_token
        while True:
            _response = await self.list_evidence_annotations(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                evidence_id=evidence_id,
                evidence_version=evidence_version,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("annotations",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_frameworks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        type: Optional["capo_assurance.types.framework_type.FrameworkType"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_frameworks_output.ListFrameworksOutput":
        """<p>Lists frameworks by type, with optional pagination. When <code>type</code> is omitted, the operation returns both MANAGED and CUSTOM frameworks.</p>

        Args:
            type (capo_assurance.types.framework_type.FrameworkType, optional): <p>The optional filter. Values are MANAGED, CUSTOM, or omit for both.</p>
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List the managed frameworks in an environment
            Lists the AWS-managed frameworks available in a governance environment before starting an assessment. Omit the type filter to page through custom frameworks as well.

            >>> await client.list_frameworks(type='MANAGED', environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_frameworks_input.ListFrameworksInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_frameworks_output.ListFrameworksOutput"
        ]:
            import capo_assurance._operations.assurance.list_frameworks

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_frameworks.async_list_frameworks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFrameworks")
        )
        input_: capo_assurance.types.list_frameworks_input.ListFrameworksInput = {
            "environment_arn": environment_arn
        }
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

    async def iter_list_frameworks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        type: Optional["capo_assurance.types.framework_type.FrameworkType"] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.framework_summary.FrameworkSummary]":
        _token = next_token
        while True:
            _response = await self.list_frameworks(
                config_overrides=config_overrides,
                type=type,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("frameworks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_inbound_invitations(
        self,
        *,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        status: Optional[
            "capo_assurance.types.invitation_status.InvitationStatus"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_inbound_invitations_output.ListInboundInvitationsOutput":
        """<p>Lists the invitations addressed to your account, across all environments. This operation returns only the invitations sent to you. You can optionally filter by status.</p>

        Args:
            status (capo_assurance.types.invitation_status.InvitationStatus, optional): <p>The lifecycle state to filter results by. When specified, the operation returns only invitations in this state.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List invitations addressed to your account
            Lists pending invitations addressed to the payments team's member account across all governance environments.

            >>> await client.list_inbound_invitations(status='PENDING')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_inbound_invitations_input.ListInboundInvitationsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_inbound_invitations_output.ListInboundInvitationsOutput"
        ]:
            import capo_assurance._operations.assurance.list_inbound_invitations

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_inbound_invitations.async_list_inbound_invitations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListInboundInvitations")
        )
        input_: capo_assurance.types.list_inbound_invitations_input.ListInboundInvitationsInput = {}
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

    async def iter_list_inbound_invitations(
        self,
        *,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        status: Optional[
            "capo_assurance.types.invitation_status.InvitationStatus"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.inbound_invitation_summary.InboundInvitationSummary]":
        _token = next_token
        while True:
            _response = await self.list_inbound_invitations(
                config_overrides=config_overrides,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("invitation_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_outbound_invitations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        status: Optional[
            "capo_assurance.types.invitation_status.InvitationStatus"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_outbound_invitations_output.ListOutboundInvitationsOutput":
        """<p>Lists the invitations that you extended from an environment you own. Supports pagination and an optional status filter.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            status (capo_assurance.types.invitation_status.InvitationStatus, optional): <p>The lifecycle state to filter results by. When specified, the operation returns only invitations in this state.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List invitations from an owned environment
            Lists the invitations the payments team extended from its governance environment to customer accounts.

            >>> await client.list_outbound_invitations(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', status='ACTIVE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_outbound_invitations_input.ListOutboundInvitationsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_outbound_invitations_output.ListOutboundInvitationsOutput"
        ]:
            import capo_assurance._operations.assurance.list_outbound_invitations

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_outbound_invitations.async_list_outbound_invitations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListOutboundInvitations")
        )
        input_: capo_assurance.types.list_outbound_invitations_input.ListOutboundInvitationsInput = {
            "environment_arn": environment_arn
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

    async def iter_list_outbound_invitations(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        status: Optional[
            "capo_assurance.types.invitation_status.InvitationStatus"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.invitation_summary.InvitationSummary]":
        _token = next_token
        while True:
            _response = await self.list_outbound_invitations(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                status=status,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("invitation_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_permission_set_assignments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_permission_set_assignments_output.ListPermissionSetAssignmentsOutput":
        """<p>Lists permission set assignments for an environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List permission set assignments
            Lists the permission set assignments in the environment to audit who has access to the payments-prod project during the PCI-DSS assessment.

            >>> await client.list_permission_set_assignments(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_permission_set_assignments_input.ListPermissionSetAssignmentsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_permission_set_assignments_output.ListPermissionSetAssignmentsOutput"
        ]:
            import capo_assurance._operations.assurance.list_permission_set_assignments

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_permission_set_assignments.async_list_permission_set_assignments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPermissionSetAssignments")
        )
        input_: capo_assurance.types.list_permission_set_assignments_input.ListPermissionSetAssignmentsInput = {
            "environment_arn": environment_arn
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

    async def iter_list_permission_set_assignments(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.permission_set_assignment.PermissionSetAssignment]":
        _token = next_token
        while True:
            _response = await self.list_permission_set_assignments(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("assignments",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_permission_sets(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_permission_sets_output.ListPermissionSetsOutput":
        """<p>Lists permission sets for an environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List permission sets
            Lists the permission sets defined in the environment to review who can be granted access during the PCI-DSS assessment.

            >>> await client.list_permission_sets(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_permission_sets_input.ListPermissionSetsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_permission_sets_output.ListPermissionSetsOutput"
        ]:
            import capo_assurance._operations.assurance.list_permission_sets

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_permission_sets.async_list_permission_sets(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPermissionSets")
        )
        input_: capo_assurance.types.list_permission_sets_input.ListPermissionSetsInput = {
            "environment_arn": environment_arn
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

    async def iter_list_permission_sets(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.permission_set_summary.PermissionSetSummary]":
        _token = next_token
        while True:
            _response = await self.list_permission_sets(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("permission_sets",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_projects(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_projects_output.ListProjectsOutput":
        """<p>Lists all projects within a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List projects
            Lists the projects in the governance environment so the payments team can find its payments-prod project.

            >>> await client.list_projects(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', max_results=25)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_projects_input.ListProjectsInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_projects_output.ListProjectsOutput"
        ]:
            import capo_assurance._operations.assurance.list_projects

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_projects.async_list_projects(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListProjects")
        )
        input_: capo_assurance.types.list_projects_input.ListProjectsInput = {
            "environment_arn": environment_arn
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

    async def iter_list_projects(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.project_summary.ProjectSummary]":
        _token = next_token
        while True:
            _response = await self.list_projects(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("projects",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tags_for_resource(
        self,
        *,
        resource_arn: "capo_assurance.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.list_tags_for_resource_output.ListTagsForResourceOutput":
        """<p>Lists tags for a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List tags for a governance environment
            Lists the tags currently applied to the governance environment.

            >>> await client.list_tags_for_resource(resource_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_tags_for_resource_input.ListTagsForResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_tags_for_resource_output.ListTagsForResourceOutput"
        ]:
            import capo_assurance._operations.assurance.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_assurance.types.list_tags_for_resource_input.ListTagsForResourceInput = {
            "resource_arn": resource_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_task_history(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        task_id: "capo_assurance.types.task_id.TaskId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_task_history_output.ListTaskHistoryOutput":
        """<p>Lists task history across assessments for a given task, ordered by most recent first.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            task_id (str): <p>The identifier of the task.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List a task's history
            Lists the history of the unique-user-ID task to show how it progressed across the payments-prod PCI-DSS assessments.

            >>> await client.list_task_history(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', task_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE66666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_task_history_input.ListTaskHistoryInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_task_history_output.ListTaskHistoryOutput"
        ]:
            import capo_assurance._operations.assurance.list_task_history

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_task_history.async_list_task_history(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.list_task_history_output.ListTaskHistoryOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.list_task_history_output

            return capo_assurance.types.list_task_history_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListTaskHistory", redact_output=_redact_output),
        )
        input_: capo_assurance.types.list_task_history_input.ListTaskHistoryInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "task_id": task_id,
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

    async def iter_list_task_history(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        task_id: "capo_assurance.types.task_id.TaskId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.task_history_entry.TaskHistoryEntry]":
        _token = next_token
        while True:
            _response = await self.list_task_history(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                framework=framework,
                framework_version=framework_version,
                control_id=control_id,
                task_id=task_id,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("history",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_tasks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.task_filter_list.TaskFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "capo_assurance.types.list_tasks_output.ListTasksOutput":
        """<p>Lists all tasks within a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The project to list tasks for. Each request is scoped to one project.</p>
            filters (list[capo_assurance.types.task_filter.TaskFilter], optional): <p>The response filter criteria. Optional. See <code>TaskFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every task in the project.</p> <p>A single-valued criterion for <code>framework</code>, <code>framework-version</code>, or <code>control-id</code> narrows the results when every broader component is also supplied. When a broader component is absent, the criterion is applied to the returned results.</p> <p>An <code>assessment-id</code> criterion returns the task history for that assessment. It accepts one value and requires single-valued <code>framework</code>, <code>framework-version</code>, and <code>control-id</code> criteria alongside it.</p>
            max_results (int, optional): <p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>
            next_token (str, optional): <p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List open tasks in a project
            Lists the open tasks in the payments-prod project so the team can see the remaining PCI-DSS remediation work.

            >>> await client.list_tasks(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', filters=[{'name': 'status', 'values': ['OPEN']}], max_results=20)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.list_tasks_input.ListTasksInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.list_tasks_output.ListTasksOutput"
        ]:
            import capo_assurance._operations.assurance.list_tasks

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.list_tasks.async_list_tasks(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTasks")
        )
        input_: capo_assurance.types.list_tasks_input.ListTasksInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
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

    async def iter_list_tasks(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        filters: Optional[
            "capo_assurance.types.task_filter_list.TaskFilterList"
        ] = None,
        max_results: Optional["capo_assurance.types.max_results.MaxResults"] = None,
        next_token: Optional[
            "capo_assurance.types.pagination_token.PaginationToken"
        ] = None,
    ) -> "AsyncIterator[capo_assurance.types.task_summary.TaskSummary]":
        _token = next_token
        while True:
            _response = await self.list_tasks(
                config_overrides=config_overrides,
                environment_arn=environment_arn,
                project=project,
                filters=filters,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("tasks",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def publish_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.publish_framework_output.PublishFrameworkOutput":
        """<p>Publishes a custom framework, transitioning its status from PENDING to ACTIVE. You can enable only ACTIVE frameworks on an environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Publish a custom framework
            Publishes a custom PCI-DSS framework so it can be enabled on the governance environment.

            >>> await client.publish_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.publish_framework_input.PublishFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.publish_framework_output.PublishFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.publish_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.publish_framework.async_publish_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("PublishFramework")
        )
        input_: capo_assurance.types.publish_framework_input.PublishFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_control_status_override(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        type: "capo_assurance.types.status_override_type.StatusOverrideType",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        requirement_id: Optional[
            "capo_assurance.types.requirement_id.RequirementId"
        ] = None,
        justification: Optional[
            "capo_assurance.types.justification.Justification"
        ] = None,
    ) -> "capo_assurance.types.put_control_status_override_output.PutControlStatusOverrideOutput":
        """<p>Marks a control, or one of its requirements, as not applicable to a project, or makes it applicable again. The decision applies only to the specified project and framework version, which must be enabled in the project.</p> <note> <p>Marking a control or requirement not applicable cancels its open remediation tasks. Making it applicable again doesn't reopen them.</p> </note> <p>If another request changes the same control at the same time, you receive a <code>ConflictException</code>. Call <code>GetControlStatus</code> before you retry.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The identifier of the control. The control must exist in the framework version.</p>
            requirement_id (str, optional): <p>The identifier of a requirement of the control. Specify it to declare or remove a decision on that requirement only. Omit it to apply the decision to the whole control. If the requirement doesn't belong to the control, AWS Assurance returns a <code>ValidationException</code>.</p>
            type (capo_assurance.types.status_override_type.StatusOverrideType): <p>The decision to declare. Specify one of the following values:</p> <ul> <li> <p> <code>NOT_APPLICABLE</code> – Excludes the control or requirement from the project's outcome. Requires a <code>justification</code>. If a decision already exists, the new justification replaces it, and AWS Assurance updates <code>declaredBy</code> and <code>declaredAt</code>.</p> </li> <li> <p> <code>NONE</code> – Removes the current decision on the specified control or requirement. If you remove the decision on a control, the decisions on its individual requirements stay in place. A requirement stays not applicable while its control is not applicable.</p> </li> </ul>
            justification (str, optional): <p>The reason that the control or requirement doesn't apply to the project. AWS Assurance keeps it as evidence for the decision. Required when <code>type</code> is <code>NOT_APPLICABLE</code>, and must contain 1–1,024 characters that aren't all whitespace. Omit it when <code>type</code> is <code>NONE</code>.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.put_control_status_override_input.PutControlStatusOverrideInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.put_control_status_override_output.PutControlStatusOverrideOutput"
        ]:
            import capo_assurance._operations.assurance.put_control_status_override

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.put_control_status_override.async_put_control_status_override(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.put_control_status_override_input.PutControlStatusOverrideInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.put_control_status_override_input

            return capo_assurance.types.put_control_status_override_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_assurance.types.put_control_status_override_output.PutControlStatusOverrideOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.put_control_status_override_output

            return capo_assurance.types.put_control_status_override_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging(
                "PutControlStatusOverride",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_assurance.types.put_control_status_override_input.PutControlStatusOverrideInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "type": type,
        }
        if requirement_id is not None:
            input_["requirement_id"] = requirement_id
        if justification is not None:
            input_["justification"] = justification

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        content: Optional[
            "capo_assurance.types.evidence_content.EvidenceContent"
        ] = None,
        title: Optional["capo_assurance.types.evidence_title.EvidenceTitle"] = None,
        description: Optional[
            "capo_assurance.types.evidence_description.EvidenceDescription"
        ] = None,
        evidence_id: Optional[str] = None,
        content_mime_type: Optional[str] = None,
        reference: Optional[
            "capo_assurance.types.evidence_reference.EvidenceReference"
        ] = None,
        connection_id: Optional[
            "capo_assurance.types.connection_id.ConnectionId"
        ] = None,
        control_references: Optional[
            "capo_assurance.types.control_reference_list.ControlReferenceList"
        ] = None,
        link_mode: Optional["capo_assurance.types.link_mode.LinkMode"] = None,
        purpose: Optional[
            "capo_assurance.types.evidence_purpose.EvidencePurpose"
        ] = None,
    ) -> "capo_assurance.types.put_evidence_output.PutEvidenceOutput":
        """<p>Adds evidence to support a compliance assessment. To add a new version of existing evidence, specify <code>evidenceId</code>.</p> <p>Provide either the file content in <code>content</code> or a link to the document in <code>reference</code>, but not both.</p>

        Args:
            environment_arn (str): <p>The Amazon Resource Name (ARN) of this governance environment.</p>
            content (bytes, optional): <p>The file content. Required for a direct upload. You can't specify both <code>content</code> and <code>reference</code>.</p>
            title (str, optional): <p>The title of the evidence. When you create new evidence, AWS Assurance derives the evidence ID from the title, in the form <code>assurance://{sanitized-title}</code>.</p> <p>Required when you specify <code>content</code>. Optional when you specify <code>reference</code>. If you omit it, AWS Assurance uses the name of the referenced document.</p>
            description (str, optional): <p>The optional description of the evidence.</p>
            evidence_id (str, optional): <p>The ID of existing evidence. Specify it to add a new version of that evidence. Omit it to create new evidence.</p>
            content_mime_type (str, optional): <p>The declared Multipurpose Internet Mail Extensions (MIME) type of the file, for example <code>application/pdf</code>. AWS Assurance checks the declared type against the actual file content. For the list of registered types, see <a href="https://www.iana.org/assignments/media-types/media-types.xhtml">Media Types</a> on the IANA website.</p>
            project (str): <p>Project scope for the evidence.</p>
            reference (str, optional): <p>A link to the document. You can't specify both <code>reference</code> and <code>content</code>. Supported formats:</p> <ul> <li> <p>For a file in GitHub, a link in the form https://github.com/{owner}/{repo}/blob/{ref}/{path}.</p> </li> <li> <p>For a document in SharePoint, any link to the document in the form https://{tenant}.sharepoint.com/{path}, including a sharing link.</p> </li> <li> <p>For an object in Amazon S3, a URI in the form s3://{bucket}/{key}. The bucket must be the evidence bucket configured for the environment.</p> </li> </ul>
            connection_id (str, optional): <p>The ID of the connection to read <code>reference</code> through, as returned by <code>ListEnvironmentConnections</code>. Each new version of the document uses this connection too.</p> <p>Use this parameter only with <code>reference</code>.</p> <p>If you omit this parameter, the operation uses the single connection that can read the document. If the environment has more than one connection to the same provider, specify this parameter.</p>
            control_references (list[capo_assurance.types.control_reference.ControlReference], optional): <p>The controls to link the evidence to when you add it. You can specify control links only when <code>purpose</code> is <code>CONTROL_EVIDENCE</code>.</p>
            link_mode (capo_assurance.types.link_mode.LinkMode, optional): <p>Specifies whether AWS Assurance analyzes the evidence and links it to relevant controls. A link shows that the evidence is relevant to a control, not that you meet the control. An assessment determines whether you meet the control. Specify one of the following values:</p> <ul> <li> <p> <code>AUTO</code> – AWS Assurance analyzes the evidence and adds control links.</p> </li> <li> <p> <code>MANUAL</code> – AWS Assurance doesn't analyze the evidence. You add control links yourself.</p> </li> </ul> <p>Automatic linking is available only to some accounts during the preview. If you omit this parameter, the default is <code>AUTO</code> for those accounts and <code>MANUAL</code> for all other accounts. Evidence whose <code>purpose</code> isn't <code>CONTROL_EVIDENCE</code> always has the mode <code>DISABLED</code>, which means that it can't be linked to controls. You can't specify <code>AUTO</code> for that evidence.</p>
            purpose (capo_assurance.types.evidence_purpose.EvidencePurpose, optional): <p>What the evidence is for. Specify one of the following values:</p> <ul> <li> <p> <code>CONTROL_EVIDENCE</code> – Evidence that supports controls.</p> </li> <li> <p> <code>FRAMEWORK_SOURCE</code> – The document that you create a custom framework from. AWS Assurance never links this evidence to controls.</p> </li> </ul> <p>You can't specify <code>SCAN_EVIDENCE</code>. If you omit this parameter, a new version keeps the purpose of the existing evidence, and new evidence uses <code>CONTROL_EVIDENCE</code>. You can't change the purpose in a new version.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Add evidence for an assessment
            Adds a user access review as evidence for the payments-prod PCI-DSS assessment.

            >>> await client.put_evidence(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', content='JVBERi0xLjQK', title='PCI-DSS user access review.pdf', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.put_evidence_input.PutEvidenceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.put_evidence_output.PutEvidenceOutput"
        ]:
            import capo_assurance._operations.assurance.put_evidence

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.put_evidence.async_put_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.put_evidence_input.PutEvidenceInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.put_evidence_input

            return capo_assurance.types.put_evidence_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutEvidence", redact_input=_redact_input),
        )
        input_: capo_assurance.types.put_evidence_input.PutEvidenceInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
        if content is not None:
            input_["content"] = content
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description
        if evidence_id is not None:
            input_["evidence_id"] = evidence_id
        if content_mime_type is not None:
            input_["content_mime_type"] = content_mime_type
        if reference is not None:
            input_["reference"] = reference
        if connection_id is not None:
            input_["connection_id"] = connection_id
        if control_references is not None:
            input_["control_references"] = control_references
        if link_mode is not None:
            input_["link_mode"] = link_mode
        if purpose is not None:
            input_["purpose"] = purpose

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def register_organization_delegated_admin(
        self,
        *,
        account_id: "capo_assurance.types.aws_account_id.AwsAccountId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.register_organization_delegated_admin_output.RegisterOrganizationDelegatedAdminOutput":
        """<p>Registers a member account of your organization as the delegated administrator for AWS Assurance. The delegated administrator can then manage organization-scoped environments together with the management account.</p> <p>Only the management account of the organization can call this operation.</p>

        Args:
            account_id (str): <p>The 12-digit AWS account ID of the member account to register as the delegated administrator. The account must be an active member of the caller's organization.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Register a delegated administrator
            Registers a member account as the AWS Assurance delegated administrator so it can help run the payments team's PCI-DSS assessment across the organization.

            >>> await client.register_organization_delegated_admin(account_id='444455556666')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.register_organization_delegated_admin_input.RegisterOrganizationDelegatedAdminInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.register_organization_delegated_admin_output.RegisterOrganizationDelegatedAdminOutput"
        ]:
            import capo_assurance._operations.assurance.register_organization_delegated_admin

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.register_organization_delegated_admin.async_register_organization_delegated_admin(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RegisterOrganizationDelegatedAdmin")
        )
        input_: capo_assurance.types.register_organization_delegated_admin_input.RegisterOrganizationDelegatedAdminInput = {
            "account_id": account_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def reject_invitation(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.reject_invitation_output.RejectInvitationOutput":
        """<p>Rejects (declines) a pending invitation. Call this operation from the invited account. This operation is idempotent—re-rejecting an already REJECTED invitation has no effect.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment that sent the invitation.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Reject an invitation
            Declines a pending invitation to connect the account to the governance environment running the PCI-DSS assessment.

            >>> await client.reject_invitation(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.reject_invitation_input.RejectInvitationInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.reject_invitation_output.RejectInvitationOutput"
        ]:
            import capo_assurance._operations.assurance.reject_invitation

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.reject_invitation.async_reject_invitation(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RejectInvitation")
        )
        input_: capo_assurance.types.reject_invitation_input.RejectInvitationInput = {
            "environment_arn": environment_arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def revoke_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        assignment_id: "capo_assurance.types.assignment_id.AssignmentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.revoke_permission_set_output.RevokePermissionSetOutput":
        """<p>Revokes a permission set assignment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            assignment_id (str): <p>The unique identifier of the permission set assignment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Revoke a permission set assignment
            Revokes the auditor's permission set assignment on the payments-prod project once the PCI-DSS assessment work is done.

            >>> await client.revoke_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', assignment_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE99999')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.revoke_permission_set_input.RevokePermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.revoke_permission_set_output.RevokePermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.revoke_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.revoke_permission_set.async_revoke_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("RevokePermissionSet")
        )
        input_: capo_assurance.types.revoke_permission_set_input.RevokePermissionSetInput = {
            "environment_arn": environment_arn,
            "assignment_id": assignment_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_assessment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        control_id: Optional["capo_assurance.types.control_id.ControlID"] = None,
        context: Optional[str] = None,
    ) -> "capo_assurance.types.start_assessment_output.StartAssessmentOutput":
        """<p>Begins a new assessment for a control or framework.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str, optional): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            project (str): <p>The name of the project.</p>
            context (str, optional): <p>The optional user-provided context or guidance for the assessment evaluation.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a PCI-DSS assessment
            Begins a PCI-DSS 4.0 assessment for a control in the payments-prod project.

            >>> await client.start_assessment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', project='payments-prod')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.start_assessment_input.StartAssessmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.start_assessment_output.StartAssessmentOutput"
        ]:
            import capo_assurance._operations.assurance.start_assessment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.start_assessment.async_start_assessment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAssessment")
        )
        input_: capo_assurance.types.start_assessment_input.StartAssessmentInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "project": project,
        }
        if control_id is not None:
            input_["control_id"] = control_id
        if context is not None:
            input_["context"] = context

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_assessment_report_export(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        control_ids: Optional[
            "capo_assurance.types.assessment_report_control_id_list.AssessmentReportControlIdList"
        ] = None,
    ) -> "capo_assurance.types.start_assessment_report_export_output.StartAssessmentReportExportOutput":
        """<p>Starts preparing an assessment report for a framework in a project. To check progress, call <code>GetAssessmentReportExport</code> until the export status is <code>COMPLETED</code>. Then call <code>GetAssessmentReportContent</code> to get the report.</p> <p>If an export for the same scope is already in progress, this operation returns the identifier of that export instead of starting a new one.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment.</p>
            project (str): <p>The project the request is scoped to.</p>
            framework (str): <p>The name of the framework to report on.</p>
            framework_version (str): <p>The version of the framework.</p>
            control_ids (list[str], optional): <p>The control to include in the report. To report on the whole framework, omit this parameter.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start an assessment report export

            >>> await client.start_assessment_report_export(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_ids=['8.2.1'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.start_assessment_report_export_input.StartAssessmentReportExportInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.start_assessment_report_export_output.StartAssessmentReportExportOutput"
        ]:
            import capo_assurance._operations.assurance.start_assessment_report_export

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.start_assessment_report_export.async_start_assessment_report_export(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartAssessmentReportExport")
        )
        input_: capo_assurance.types.start_assessment_report_export_input.StartAssessmentReportExportInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
        }
        if control_ids is not None:
            input_["control_ids"] = control_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_resource_activities_query(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        actor_arn: "capo_assurance.types.resource_arn.ResourceArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        start_time: Optional[datetime.datetime] = None,
        end_time: Optional[datetime.datetime] = None,
        aggregation_levels: Optional[
            "capo_assurance.types.activity_aggregation_level_list.ActivityAggregationLevelList"
        ] = None,
        filters: Optional[
            "capo_assurance.types.resource_activities_filter_list.ResourceActivitiesFilterList"
        ] = None,
    ) -> "capo_assurance.types.start_resource_activities_query_output.StartResourceActivitiesQueryOutput":
        """<p>Starts a query of the AWS API calls that an artificial intelligence (AI) agent on Amazon Bedrock AgentCore Runtime made. Use the results to audit which resources the agent touched in your account. Returns a query ID. To check the status of the query and get its results, call <code>GetResourceActivitiesQueryResults</code>.</p> <p>The agent runtime that you query must be in your AWS account.</p>

        Args:
            environment_arn (str): <p>The ARN of the environment to query in.</p>
            project (str): <p>The project to query in.</p>
            actor_arn (str): <p>The ARN of the agent runtime whose activity to query. The agent runtime must be in your AWS account.</p>
            start_time (datetime.datetime, optional): <p>The start of the time range to query, inclusive. The default is 24 hours before the request.</p>
            end_time (datetime.datetime, optional): <p>The end of the time range to query, exclusive. The default is the time of the request.</p>
            aggregation_levels (list[capo_assurance.types.activity_aggregation_level.ActivityAggregationLevel], optional): <p>The ways to group the results. By default, the results include every grouping. Valid values:</p> <ul> <li> <p> <code>ACTION</code> – Call counts for each AWS service and API action.</p> </li> <li> <p> <code>RESOURCE</code> – Call counts for each resource.</p> </li> <li> <p> <code>SESSION</code> – The agent sessions in the time range.</p> </li> </ul>
            filters (list[capo_assurance.types.resource_activities_filter.ResourceActivitiesFilter], optional): <p>The filters to apply to the results. A result must match every filter. Within one filter, a result must match at least one of the values. If you don't specify any filters, the query returns all activity in the time range.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.start_resource_activities_query_input.StartResourceActivitiesQueryInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.start_resource_activities_query_output.StartResourceActivitiesQueryOutput"
        ]:
            import capo_assurance._operations.assurance.start_resource_activities_query

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.start_resource_activities_query.async_start_resource_activities_query(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("StartResourceActivitiesQuery")
        )
        input_: capo_assurance.types.start_resource_activities_query_input.StartResourceActivitiesQueryInput = {
            "environment_arn": environment_arn,
            "project": project,
            "actor_arn": actor_arn,
        }
        if start_time is not None:
            input_["start_time"] = start_time
        if end_time is not None:
            input_["end_time"] = end_time
        if aggregation_levels is not None:
            input_["aggregation_levels"] = aggregation_levels
        if filters is not None:
            input_["filters"] = filters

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
        resource_arn: "capo_assurance.types.resource_arn.ResourceArn",
        tags: "capo_assurance.types.tag_list.TagList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.tag_resource_output.TagResourceOutput":
        """<p>Adds or overwrites tags on a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tags (list[capo_assurance.types.tag.Tag]): <p>The tags attached to the resource, as key-value pairs.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Tag a governance environment
            Applies compliance-program and team tags to the governance environment so the payments team can track it alongside their other resources.

            >>> await client.tag_resource(resource_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', tags=[{'key': 'compliance-program', 'value': 'pci-dss'}, {'key': 'team', 'value': 'payments'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.tag_resource_input.TagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.tag_resource_output.TagResourceOutput"
        ]:
            import capo_assurance._operations.assurance.tag_resource

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_assurance.types.tag_resource_input.TagResourceInput = {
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
        resource_arn: "capo_assurance.types.resource_arn.ResourceArn",
        tag_keys: "capo_assurance.types.tag_key_list.TagKeyList",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
    ) -> "capo_assurance.types.untag_resource_output.UntagResourceOutput":
        """<p>Removes tags from a resource.</p>

        Args:
            resource_arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            tag_keys (list[str]): <p>The keys of the tags to remove from the resource.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Remove a tag from a governance environment
            Removes the team tag from the governance environment when ownership of the environment changes.

            >>> await client.untag_resource(resource_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', tag_keys=['team'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.untag_resource_input.UntagResourceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.untag_resource_output.UntagResourceOutput"
        ]:
            import capo_assurance._operations.assurance.untag_resource

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_assurance.types.untag_resource_input.UntagResourceInput = {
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

    async def update_comment(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        comment_id: "capo_assurance.types.comment_id.CommentId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        content: Optional["capo_assurance.types.comment_content.CommentContent"] = None,
    ) -> "capo_assurance.types.update_comment_output.UpdateCommentOutput":
        """<p>Modifies the content of an existing comment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            comment_id (str): <p>The unique identifier of the comment.</p>
            content (str, optional): <p>The replacement free-text content of the comment.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a comment on a control
            Revises an existing reviewer note on a control after the requested evidence is attached.

            >>> await client.update_comment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', comment_id='1773484200000', content='Evidence attached; the Q1 cardholder data environment scan is complete.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_comment_input.UpdateCommentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_comment_output.UpdateCommentOutput"
        ]:
            import capo_assurance._operations.assurance.update_comment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_comment.async_update_comment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.update_comment_input.UpdateCommentInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.update_comment_input

            return capo_assurance.types.update_comment_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateComment", redact_input=_redact_input),
        )
        input_: capo_assurance.types.update_comment_input.UpdateCommentInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "comment_id": comment_id,
        }
        if content is not None:
            input_["content"] = content

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_control(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        parent_control_id: Optional["capo_assurance.types.control_id.ControlID"] = None,
        title: Optional["capo_assurance.types.control_title.ControlTitle"] = None,
        description: Optional[
            "capo_assurance.types.control_description.ControlDescription"
        ] = None,
        requirements: Optional[
            "capo_assurance.types.requirement_list.RequirementList"
        ] = None,
        display_order: Optional[
            "capo_assurance.types.display_order.DisplayOrder"
        ] = None,
        control_intents: Optional[
            "capo_assurance.types.control_intent_list.ControlIntentList"
        ] = None,
        workflow_type: Optional[
            "capo_assurance.types.workflow_type.WorkflowType"
        ] = None,
    ) -> "capo_assurance.types.update_control_output.UpdateControlOutput":
        """<p>Updates a custom control. Supply only the fields you want to change; the operation leaves omitted fields unchanged.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            parent_control_id (str, optional): <p>The identifier of the parent control group.</p>
            title (str, optional): <p>The new display name for the control. Omit to leave it unchanged.</p>
            description (str, optional): <p>The new description for the control. Omit to leave it unchanged.</p>
            requirements (list[capo_assurance.types.requirement.Requirement], optional): <p>The replacement set of requirements. Supplying this replaces the control's existing requirements in full; omit to leave them unchanged.</p>
            display_order (int, optional): <p>The ordering key that determines the display sequence within the framework.</p>
            control_intents (list[str], optional): <p>The technical control intents that classify how an assessment evaluates this leaf control. Supplying at least one intent makes the control eligible for automated scanning. Leaf controls only.</p>
            workflow_type (capo_assurance.types.workflow_type.WorkflowType, optional): <p>The optional evaluation workflow type. When omitted and controlIntents are present, the service defaults this to automated-scan. Leaf controls only.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a control
            Revises the description of a custom control in the payments team's draft framework, before it is published, to clarify what the payments-prod assessment will check for.

            >>> await client.update_control(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1.1', description='Requires cardholder data at rest to be encrypted with a customer-managed KMS key.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_control_input.UpdateControlInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_control_output.UpdateControlOutput"
        ]:
            import capo_assurance._operations.assurance.update_control

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_control.async_update_control(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateControl")
        )
        input_: capo_assurance.types.update_control_input.UpdateControlInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }
        if parent_control_id is not None:
            input_["parent_control_id"] = parent_control_id
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description
        if requirements is not None:
            input_["requirements"] = requirements
        if display_order is not None:
            input_["display_order"] = display_order
        if control_intents is not None:
            input_["control_intents"] = control_intents
        if workflow_type is not None:
            input_["workflow_type"] = workflow_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_control_group(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        title: Optional["capo_assurance.types.control_title.ControlTitle"] = None,
        description: Optional[
            "capo_assurance.types.control_description.ControlDescription"
        ] = None,
        display_order: Optional[
            "capo_assurance.types.display_order.DisplayOrder"
        ] = None,
    ) -> "capo_assurance.types.update_control_group_output.UpdateControlGroupOutput":
        """<p>Updates a control group.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            title (str, optional): <p>The new display name for the control group. Omit to leave it unchanged.</p>
            description (str, optional): <p>The new description for the control group. Omit to leave it unchanged.</p>
            display_order (int, optional): <p>The ordering key that determines the display sequence within the framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a control group
            Renames a control group in the payments team's draft custom framework, before it is published, so its title reflects the payments-prod scope.

            >>> await client.update_control_group(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', control_id='PAY-1', title='Payments data protection (payments-prod)')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_control_group_input.UpdateControlGroupInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_control_group_output.UpdateControlGroupOutput"
        ]:
            import capo_assurance._operations.assurance.update_control_group

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_control_group.async_update_control_group(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateControlGroup")
        )
        input_: capo_assurance.types.update_control_group_input.UpdateControlGroupInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
        }
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description
        if display_order is not None:
            input_["display_order"] = display_order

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
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        description: Optional[
            "capo_assurance.types.environment_description.EnvironmentDescription"
        ] = None,
        identity_store: Optional[
            "capo_assurance.types.identity_store_update.IdentityStoreUpdate"
        ] = None,
        operator_role: Optional["capo_assurance.types.iam_role_arn.IamRoleArn"] = None,
        kms_key_arn: Optional[
            "capo_assurance.types.optional_kms_key_arn.OptionalKmsKeyArn"
        ] = None,
        regions: Optional["capo_assurance.types.region_list.RegionList"] = None,
        environment_scope: Optional[
            "capo_assurance.types.environment_scope.EnvironmentScope"
        ] = None,
        organizational_unit_ids: Optional[
            "capo_assurance.types.organizational_unit_ids_update.OrganizationalUnitIdsUpdate"
        ] = None,
    ) -> "capo_assurance.types.update_environment_output.UpdateEnvironmentOutput":
        """<p>Updates a governance environment.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            description (str, optional): <p>A description of the environment.</p>
            identity_store (capo_assurance.types.identity_store_update.IdentityStoreUpdate, optional): <p>The update to the identity store configuration. You can provide a new configuration or disable the identity store.</p>
            operator_role (str, optional): <p>The IAM role that AWS Assurance assumes to issue temporary credentials to operators who use your application. The role's trust policy must allow the AWS Assurance service principal to call <code>sts:AssumeRole</code>.</p>
            kms_key_arn (str, optional): <p>The ARN of the AWS KMS key that encrypts evidence. To change the key, specify a new ARN. To remove the key, specify an empty string.</p>
            regions (list[str], optional): <p>The AWS Regions to evaluate across. Replaces existing list. Send empty list to revert to all generally available Regions in the partition.</p>
            environment_scope (capo_assurance.types.environment_scope.EnvironmentScope, optional): <p>The set of AWS accounts this environment evaluates.</p> <p>ORGANIZATION: convert the environment into an organization environment. Only valid when the environment is owned by the organization's management account and AWS Organizations trusted access for AWS Assurance is enabled; you must be in that organization. Idempotent when the scope is already ORGANIZATION.</p> <p>SINGLE_ACCOUNT: revert the environment to evaluating only its own account. This operation is idempotent when the scope is already SINGLE_ACCOUNT. After this change, the environment no longer evaluates organization member accounts.</p> <p>null or omitted: leaves the environment's scope unchanged.</p>
            organizational_unit_ids (capo_assurance.types.organizational_unit_ids_update.OrganizationalUnitIdsUpdate, optional): <p>The replacement organizational unit scope for the environment. Provide a replacement list of organizational units, or set cleared to evaluate the entire organization. Only valid on an organization environment, or together with a scope change to ORGANIZATION. Null or omitted leaves organizational unit scoping unchanged.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a governance environment
            Updates the description of the payments team's governance environment.

            >>> await client.update_environment(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', description="Governance environment for the payments team's PCI-DSS assessment (Q1 scope).")
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_environment_input.UpdateEnvironmentInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_environment_output.UpdateEnvironmentOutput"
        ]:
            import capo_assurance._operations.assurance.update_environment

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_environment.async_update_environment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateEnvironment")
        )
        input_: capo_assurance.types.update_environment_input.UpdateEnvironmentInput = {
            "environment_arn": environment_arn
        }
        if description is not None:
            input_["description"] = description
        if identity_store is not None:
            input_["identity_store"] = identity_store
        if operator_role is not None:
            input_["operator_role"] = operator_role
        if kms_key_arn is not None:
            input_["kms_key_arn"] = kms_key_arn
        if regions is not None:
            input_["regions"] = regions
        if environment_scope is not None:
            input_["environment_scope"] = environment_scope
        if organizational_unit_ids is not None:
            input_["organizational_unit_ids"] = organizational_unit_ids

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_evidence(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        evidence_id: str,
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        title: Optional["capo_assurance.types.evidence_title.EvidenceTitle"] = None,
        description: Optional[
            "capo_assurance.types.evidence_description.EvidenceDescription"
        ] = None,
        add_control_reference_links: Optional[
            "capo_assurance.types.control_reference_list.ControlReferenceList"
        ] = None,
        remove_control_reference_links: Optional[
            "capo_assurance.types.control_reference_list.ControlReferenceList"
        ] = None,
        link_mode: Optional["capo_assurance.types.link_mode.LinkMode"] = None,
    ) -> "capo_assurance.types.update_evidence_output.UpdateEvidenceOutput":
        """<p>Updates evidence metadata and manages control links (add or remove) and re-analysis without creating a new evidence version.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            evidence_id (str): <p>The unique identifier of the evidence item.</p>
            title (str, optional): <p>The optional new title.</p>
            description (str, optional): <p>The optional new description.</p>
            add_control_reference_links (list[capo_assurance.types.control_reference.ControlReference], optional): <p>The control links to add.</p>
            remove_control_reference_links (list[capo_assurance.types.control_reference.ControlReference], optional): <p>The control links to remove. AWS Assurance doesn't suggest removed links again.</p>
            link_mode (capo_assurance.types.link_mode.LinkMode, optional): <p>Controls whether AWS Assurance analyzes the latest version of the evidence again and suggests new control links. Specify one of the following values:</p> <ul> <li> <p> <code>AUTO</code> – Starts an analysis. The analysis only adds links. It keeps existing links, and it doesn't suggest links that you removed.</p> </li> <li> <p> <code>MANUAL</code> – Doesn't run an analysis. This is the default if you omit this parameter.</p> </li> </ul> <p>You can't specify <code>DISABLED</code>. If an analysis that started less than 10 minutes ago is still running, AWS Assurance returns a <code>ConflictException</code>. Other changes in the same request might already be applied, so it's safe to retry.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Link evidence to a control
            Links the user access review evidence to a PCI-DSS control in the payments-prod project.

            >>> await client.update_evidence(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', evidence_id='assurance://PCI-DSS-user-access-review.pdf', add_control_reference_links=[{'framework': 'AWS:PCI-DSS', 'frameworkVersion': '4', 'controlId': '8.2.1'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_evidence_input.UpdateEvidenceInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_evidence_output.UpdateEvidenceOutput"
        ]:
            import capo_assurance._operations.assurance.update_evidence

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_evidence.async_update_evidence(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_assurance.types.update_evidence_input.UpdateEvidenceInput",
        ) -> dict[str, Any]:
            import capo_assurance.types.update_evidence_input

            return capo_assurance.types.update_evidence_input._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateEvidence", redact_input=_redact_input),
        )
        input_: capo_assurance.types.update_evidence_input.UpdateEvidenceInput = {
            "environment_arn": environment_arn,
            "project": project,
            "evidence_id": evidence_id,
        }
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description
        if add_control_reference_links is not None:
            input_["add_control_reference_links"] = add_control_reference_links
        if remove_control_reference_links is not None:
            input_["remove_control_reference_links"] = remove_control_reference_links
        if link_mode is not None:
            input_["link_mode"] = link_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_framework(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        title: Optional["capo_assurance.types.framework_title.FrameworkTitle"] = None,
        description: Optional[
            "capo_assurance.types.framework_description.FrameworkDescription"
        ] = None,
    ) -> "capo_assurance.types.update_framework_output.UpdateFrameworkOutput":
        """<p>Updates the title or description of a custom framework. You cannot change its name or version. You can update only custom frameworks; managed frameworks are read-only.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            title (str, optional): <p>The human-readable title of the framework.</p>
            description (str, optional): <p>A description of the framework.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a custom framework
            Updates the title and description of a custom PCI-DSS framework.

            >>> await client.update_framework(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', framework='payments-pci-dss', framework_version='1.0', title='Payments PCI-DSS v4 Framework (2026)', description='Updated custom control framework for the payments team PCI-DSS v4 assessment.')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_framework_input.UpdateFrameworkInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_framework_output.UpdateFrameworkOutput"
        ]:
            import capo_assurance._operations.assurance.update_framework

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_framework.async_update_framework(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateFramework")
        )
        input_: capo_assurance.types.update_framework_input.UpdateFrameworkInput = {
            "environment_arn": environment_arn,
            "framework": framework,
            "framework_version": framework_version,
        }
        if title is not None:
            input_["title"] = title
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_permission_set(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        permission_set_id: "capo_assurance.types.permission_set_id.PermissionSetId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        name: Optional[
            "capo_assurance.types.permission_set_name.PermissionSetName"
        ] = None,
        description: Optional[
            "capo_assurance.types.permission_set_description.PermissionSetDescription"
        ] = None,
        permissions: Optional[
            "capo_assurance.types.permissions_list.PermissionsList"
        ] = None,
    ) -> "capo_assurance.types.update_permission_set_output.UpdatePermissionSetOutput":
        """<p>Updates an existing permission set. Omitted fields are left unchanged. Returns no content; retrieve the updated attributes with GetPermissionSet.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            permission_set_id (str): <p>The identifier of the permission set.</p>
            name (str, optional): <p>The name of the permission set.</p>
            description (str, optional): <p>A description of the permission set.</p>
            permissions (list[str], optional): <p>The permissions granted by the permission set.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a permission set
            Upgrades the payments auditor permission set from reviewing assessments to running them.

            >>> await client.update_permission_set(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', permission_set_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE88888', description='Access for the payments compliance team to run the PCI-DSS assessment and manage its projects.', permissions=['run_assessments', 'manage_projects'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_permission_set_input.UpdatePermissionSetInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_permission_set_output.UpdatePermissionSetOutput"
        ]:
            import capo_assurance._operations.assurance.update_permission_set

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_permission_set.async_update_permission_set(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdatePermissionSet")
        )
        input_: capo_assurance.types.update_permission_set_input.UpdatePermissionSetInput = {
            "environment_arn": environment_arn,
            "permission_set_id": permission_set_id,
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if permissions is not None:
            input_["permissions"] = permissions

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
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        resource_filters: Optional[
            "capo_assurance.types.resource_filters_list.ResourceFiltersList"
        ] = None,
    ) -> "capo_assurance.types.update_project_output.UpdateProjectOutput":
        """<p>Updates an existing project. Omit any field to leave it unchanged.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            resource_filters (list[str], optional): <p>The filters that determine which resources are in scope.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Update a project
            Broadens the payments-prod project's scope to also include the account's S3 buckets during the PCI-DSS assessment.

            >>> await client.update_project(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', resource_filters=['tag:app=payments-prod', 'region:us-east-1 resourcetype:rds:db', 'region:us-east-1 resourcetype:s3:bucket'])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_project_input.UpdateProjectInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_project_output.UpdateProjectOutput"
        ]:
            import capo_assurance._operations.assurance.update_project

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_project.async_update_project(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UpdateProject")
        )
        input_: capo_assurance.types.update_project_input.UpdateProjectInput = {
            "environment_arn": environment_arn,
            "project": project,
        }
        if resource_filters is not None:
            input_["resource_filters"] = resource_filters

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_task(
        self,
        *,
        environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn",
        project: "capo_assurance.types.project_name.ProjectName",
        framework: "capo_assurance.types.framework_name.FrameworkName",
        framework_version: "capo_assurance.types.framework_version.FrameworkVersion",
        control_id: "capo_assurance.types.control_id.ControlID",
        task_id: "capo_assurance.types.task_id.TaskId",
        config_overrides: Optional[AsyncAssuranceClientConfig] = None,
        assessment_id: Optional[
            "capo_assurance.types.assessment_id.AssessmentId"
        ] = None,
        status: Optional["capo_assurance.types.task_status.TaskStatus"] = None,
        due_at: Optional[datetime.datetime] = None,
        priority: Optional["capo_assurance.types.task_priority.TaskPriority"] = None,
    ) -> "capo_assurance.types.update_task_output.UpdateTaskOutput":
        """<p>Updates an existing task.</p>

        Args:
            environment_arn (str): <p>The ARN of this governance environment.</p>
            project (str): <p>The name of the project.</p>
            framework (str): <p>The name of the compliance framework.</p>
            framework_version (str): <p>The version of the compliance framework.</p>
            control_id (str): <p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>
            assessment_id (str, optional): <p>The identifier of the assessment.</p>
            task_id (str): <p>The identifier of the task.</p>
            status (capo_assurance.types.task_status.TaskStatus, optional): <p>The lifecycle state to set on the task.</p>
            due_at (datetime.datetime, optional): <p>The new deadline for the task.</p>
            priority (capo_assurance.types.task_priority.TaskPriority, optional): <p>The relative priority of the item.</p>

        Raises:
            capo_assurance.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action. This error occurs when the request is unauthenticated, or is authenticated but lacks permission to invoke the operation.</p>
            capo_assurance.errors.conflict_exception.ConflictException: <p>A conflict occurred (for example, resource already exists).</p>
            capo_assurance.errors.internal_server_exception.InternalServerException: <p>An internal server error occurred.</p>
            capo_assurance.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource was not found.</p>
            capo_assurance.errors.throttling_exception.ThrottlingException: <p>The request was throttled.</p>
            capo_assurance.errors.validation_exception.ValidationException: <p>The request failed validation.</p>
            capo_assurance.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Mark a task complete
            Marks the task complete after the payments team replaces the shared database account with per-user IDs.

            >>> await client.update_task(environment_arn='arn:aws:assurance:us-east-1:111122223333:environment/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111', project='payments-prod', framework='AWS:PCI-DSS', framework_version='4', control_id='8.2.1', task_id='a1b2c3d4-5678-90ab-cdef-EXAMPLE66666', status='COMPLETED')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_assurance.types.update_task_input.UpdateTaskInput]",
        ) -> AsyncOperationResponse[
            "capo_assurance.types.update_task_output.UpdateTaskOutput"
        ]:
            import capo_assurance._operations.assurance.update_task

            (
                output,
                http_response,
            ) = await capo_assurance._operations.assurance.update_task.async_update_task(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_assurance.types.update_task_output.UpdateTaskOutput",
        ) -> dict[str, Any]:
            import capo_assurance.types.update_task_output

            return capo_assurance.types.update_task_output._redact_sensitive(output)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("UpdateTask", redact_output=_redact_output),
        )
        input_: capo_assurance.types.update_task_input.UpdateTaskInput = {
            "environment_arn": environment_arn,
            "project": project,
            "framework": framework,
            "framework_version": framework_version,
            "control_id": control_id,
            "task_id": task_id,
        }
        if assessment_id is not None:
            input_["assessment_id"] = assessment_id
        if status is not None:
            input_["status"] = status
        if due_at is not None:
            input_["due_at"] = due_at
        if priority is not None:
            input_["priority"] = priority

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
