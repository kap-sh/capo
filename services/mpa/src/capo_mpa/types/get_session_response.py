"""Generated from Smithy shape ``com.amazonaws.mpa#GetSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mpa.types.account_id
    import capo_mpa.types.action_completion_strategy
    import capo_mpa.types.action_name
    import capo_mpa.types.additional_security_requirements
    import capo_mpa.types.approval_strategy_response
    import capo_mpa.types.approval_team_arn
    import capo_mpa.types.approval_team_name
    import capo_mpa.types.description
    import capo_mpa.types.get_session_response_approver_responses
    import capo_mpa.types.iso_timestamp
    import capo_mpa.types.message
    import capo_mpa.types.region
    import capo_mpa.types.requester_comment
    import capo_mpa.types.service_principal
    import capo_mpa.types.session_arn
    import capo_mpa.types.session_execution_status
    import capo_mpa.types.session_metadata
    import capo_mpa.types.session_status
    import capo_mpa.types.session_status_code
    import capo_mpa.types.string


class GetSessionResponse(TypedDict, closed=True):
    session_arn: NotRequired["capo_mpa.types.session_arn.SessionArn"]
    """<p>Amazon Resource Name (ARN) for the session.</p>"""
    approval_team_arn: NotRequired["capo_mpa.types.approval_team_arn.ApprovalTeamArn"]
    """<p>Amazon Resource Name (ARN) for the approval team.</p>"""
    approval_team_name: NotRequired[
        "capo_mpa.types.approval_team_name.ApprovalTeamName"
    ]
    """<p>Name of the approval team.</p>"""
    protected_resource_arn: NotRequired["capo_mpa.types.string.String"]
    """<p>Amazon Resource Name (ARN) for the protected operation.</p>"""
    approval_strategy: NotRequired[
        "capo_mpa.types.approval_strategy_response.ApprovalStrategyResponse"
    ]
    """<p>An <code>ApprovalStrategyResponse</code> object. Contains details for how the team grants approval</p>"""
    number_of_approvers: NotRequired["int"]
    """<p>Total number of approvers in the session.</p>"""
    initiation_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the session was initiated.</p>"""
    expiration_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the session will expire.</p>"""
    completion_time: NotRequired["capo_mpa.types.iso_timestamp.IsoTimestamp"]
    """<p>Timestamp when the session completed.</p>"""
    description: NotRequired["capo_mpa.types.description.Description"]
    """<p>Description for the session.</p>"""
    metadata: NotRequired["capo_mpa.types.session_metadata.SessionMetadata"]
    """<p>Metadata for the session.</p>"""
    status: NotRequired["capo_mpa.types.session_status.SessionStatus"]
    """<p>Status for the session. For example, if the team has approved the requested operation.</p>"""
    status_code: NotRequired["capo_mpa.types.session_status_code.SessionStatusCode"]
    """<p>Status code of the session.</p>"""
    status_message: NotRequired["capo_mpa.types.message.Message"]
    """<p>Message describing the status for session.</p>"""
    execution_status: NotRequired[
        "capo_mpa.types.session_execution_status.SessionExecutionStatus"
    ]
    """<p>Status for the protected operation. For example, if the operation is <code>PENDING</code>.</p>"""
    action_name: NotRequired["capo_mpa.types.action_name.ActionName"]
    """<p>Name of the protected operation.</p>"""
    requester_service_principal: NotRequired[
        "capo_mpa.types.service_principal.ServicePrincipal"
    ]
    """<p> <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services">Service principal</a> for the service associated with the protected operation.</p>"""
    requester_principal_arn: NotRequired["capo_mpa.types.string.String"]
    """<p> <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/intro-structure.html#intro-structure-request">IAM principal</a> that made the operation request.</p>"""
    requester_account_id: NotRequired["capo_mpa.types.account_id.AccountId"]
    """<p>ID for the account that made the operation request.</p>"""
    requester_region: NotRequired["capo_mpa.types.region.Region"]
    """<p>Amazon Web Services Region where the operation request originated.</p>"""
    requester_comment: NotRequired["capo_mpa.types.requester_comment.RequesterComment"]
    """<p>Message from the account that made the operation request</p>"""
    action_completion_strategy: NotRequired[
        "capo_mpa.types.action_completion_strategy.ActionCompletionStrategy"
    ]
    """<p>Strategy for executing the protected operation. <code>AUTO_COMPLETION_UPON_APPROVAL</code> means the operation is automatically executed using the requester's permissions, if approved.</p>"""
    approver_responses: NotRequired[
        "capo_mpa.types.get_session_response_approver_responses.GetSessionResponseApproverResponses"
    ]
    """<p>An array of <code>GetSessionResponseApproverResponse</code> objects. Contains details for approver responses in the session.</p>"""
    additional_security_requirements: NotRequired[
        "capo_mpa.types.additional_security_requirements.AdditionalSecurityRequirements"
    ]
    """<p>A list of <code>AdditionalSecurityRequirement</code> applied to the session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSessionResponse:
    out: GetSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SessionArn") is not None:
        out["session_arn"] = data["SessionArn"]
    if data.get("ApprovalTeamArn") is not None:
        out["approval_team_arn"] = data["ApprovalTeamArn"]
    if data.get("ApprovalTeamName") is not None:
        out["approval_team_name"] = data["ApprovalTeamName"]
    if data.get("ProtectedResourceArn") is not None:
        out["protected_resource_arn"] = data["ProtectedResourceArn"]
    if data.get("ApprovalStrategy") is not None:
        import capo_mpa.types.approval_strategy_response

        out["approval_strategy"] = (
            capo_mpa.types.approval_strategy_response._deserialize_json(
                data["ApprovalStrategy"]
            )
        )
    if data.get("NumberOfApprovers") is not None:
        out["number_of_approvers"] = data["NumberOfApprovers"]
    if data.get("InitiationTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["initiation_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["InitiationTime"]
        )
    if data.get("ExpirationTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["expiration_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["ExpirationTime"]
        )
    if data.get("CompletionTime") is not None:
        import capo_mpa.types.iso_timestamp

        out["completion_time"] = capo_mpa.types.iso_timestamp._deserialize_json(
            data["CompletionTime"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Metadata") is not None:
        import capo_mpa.types.session_metadata

        out["metadata"] = capo_mpa.types.session_metadata._deserialize_json(
            data["Metadata"]
        )
    if data.get("Status") is not None:
        import capo_mpa.types.session_status

        out["status"] = capo_mpa.types.session_status._deserialize_json(data["Status"])
    if data.get("StatusCode") is not None:
        import capo_mpa.types.session_status_code

        out["status_code"] = capo_mpa.types.session_status_code._deserialize_json(
            data["StatusCode"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ExecutionStatus") is not None:
        import capo_mpa.types.session_execution_status

        out["execution_status"] = (
            capo_mpa.types.session_execution_status._deserialize_json(
                data["ExecutionStatus"]
            )
        )
    if data.get("ActionName") is not None:
        out["action_name"] = data["ActionName"]
    if data.get("RequesterServicePrincipal") is not None:
        out["requester_service_principal"] = data["RequesterServicePrincipal"]
    if data.get("RequesterPrincipalArn") is not None:
        out["requester_principal_arn"] = data["RequesterPrincipalArn"]
    if data.get("RequesterAccountId") is not None:
        out["requester_account_id"] = data["RequesterAccountId"]
    if data.get("RequesterRegion") is not None:
        out["requester_region"] = data["RequesterRegion"]
    if data.get("RequesterComment") is not None:
        out["requester_comment"] = data["RequesterComment"]
    if data.get("ActionCompletionStrategy") is not None:
        import capo_mpa.types.action_completion_strategy

        out["action_completion_strategy"] = (
            capo_mpa.types.action_completion_strategy._deserialize_json(
                data["ActionCompletionStrategy"]
            )
        )
    if data.get("ApproverResponses") is not None:
        import capo_mpa.types.get_session_response_approver_responses

        out["approver_responses"] = (
            capo_mpa.types.get_session_response_approver_responses._deserialize_json(
                data["ApproverResponses"]
            )
        )
    if data.get("AdditionalSecurityRequirements") is not None:
        import capo_mpa.types.additional_security_requirements

        out["additional_security_requirements"] = (
            capo_mpa.types.additional_security_requirements._deserialize_json(
                data["AdditionalSecurityRequirements"]
            )
        )
    return out


def _redact_sensitive(value: GetSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        out["metadata"] = "*** Sensitive Data Redacted ***"
    if "requester_comment" in value:
        out["requester_comment"] = "*** Sensitive Data Redacted ***"
    return out
