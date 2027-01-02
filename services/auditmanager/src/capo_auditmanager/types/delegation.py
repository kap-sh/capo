"""Generated from Smithy shape ``com.amazonaws.auditmanager#Delegation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_name
    import capo_auditmanager.types.control_set_id
    import capo_auditmanager.types.created_by
    import capo_auditmanager.types.delegation_comment
    import capo_auditmanager.types.delegation_status
    import capo_auditmanager.types.iam_arn
    import capo_auditmanager.types.role_type
    import capo_auditmanager.types.timestamp
    import capo_auditmanager.types.uuid


class Delegation(TypedDict, closed=True):
    id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The unique identifier for the delegation. </p>"""
    assessment_name: NotRequired[
        "capo_auditmanager.types.assessment_name.AssessmentName"
    ]
    """<p> The name of the assessment that's associated with the delegation. </p>"""
    assessment_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the assessment that's associated with the delegation. </p>"""
    status: NotRequired["capo_auditmanager.types.delegation_status.DelegationStatus"]
    """<p> The status of the delegation. </p>"""
    role_arn: NotRequired["capo_auditmanager.types.iam_arn.IamArn"]
    """<p> The Amazon Resource Name (ARN) of the IAM role. </p>"""
    role_type: NotRequired["capo_auditmanager.types.role_type.RoleType"]
    """<p> The type of customer persona. </p> <note> <p>In <code>CreateAssessment</code>, <code>roleType</code> can only be <code>PROCESS_OWNER</code>. </p> <p>In <code>UpdateSettings</code>, <code>roleType</code> can only be <code>PROCESS_OWNER</code>.</p> <p>In <code>BatchCreateDelegationByAssessment</code>, <code>roleType</code> can only be <code>RESOURCE_OWNER</code>.</p> </note>"""
    creation_time: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> Specifies when the delegation was created. </p>"""
    last_updated: NotRequired["capo_auditmanager.types.timestamp.Timestamp"]
    """<p> Specifies when the delegation was last updated. </p>"""
    control_set_id: NotRequired["capo_auditmanager.types.control_set_id.ControlSetId"]
    """<p> The identifier for the control set that's associated with the delegation. </p>"""
    comment: NotRequired["capo_auditmanager.types.delegation_comment.DelegationComment"]
    """<p> The comment that's related to the delegation. </p>"""
    created_by: NotRequired["capo_auditmanager.types.created_by.CreatedBy"]
    """<p> The user or role that created the delegation. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Delegation:
    out: Delegation = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("assessmentName") is not None:
        out["assessment_name"] = data["assessmentName"]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    if data.get("status") is not None:
        import capo_auditmanager.types.delegation_status

        out["status"] = capo_auditmanager.types.delegation_status._deserialize_json(
            data["status"]
        )
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("roleType") is not None:
        import capo_auditmanager.types.role_type

        out["role_type"] = capo_auditmanager.types.role_type._deserialize_json(
            data["roleType"]
        )
    if data.get("creationTime") is not None:
        import capo_auditmanager.types.timestamp

        out["creation_time"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastUpdated") is not None:
        import capo_auditmanager.types.timestamp

        out["last_updated"] = capo_auditmanager.types.timestamp._deserialize_json(
            data["lastUpdated"]
        )
    if data.get("controlSetId") is not None:
        out["control_set_id"] = data["controlSetId"]
    if data.get("comment") is not None:
        out["comment"] = data["comment"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    return out
