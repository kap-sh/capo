"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#UpdatePublisherAssociationApprovalStatusRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.association_approval_status
    import capo_agent_registry_control.types.registry_record_arn
    import capo_agent_registry_control.types.status_reason


class UpdatePublisherAssociationApprovalStatusRequest(TypedDict, closed=True):
    record_arn: (
        "capo_agent_registry_control.types.registry_record_arn.RegistryRecordArn"
    )
    """<p>The Amazon Resource Name (ARN) of the registry record whose publisher association you're deciding on.</p>"""
    approval_status: "capo_agent_registry_control.types.association_approval_status.AssociationApprovalStatus"
    """<p>The decision on the association: <code>APPROVED</code> or <code>REJECTED</code>.</p>"""
    approval_status_reason: (
        "capo_agent_registry_control.types.status_reason.StatusReason"
    )
    """<p>The reason for the decision. Can be an empty string, and can be up to 255 characters long.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePublisherAssociationApprovalStatusRequest) -> dict:
    out: dict = {}
    import capo_agent_registry_control.types.association_approval_status

    out["approvalStatus"] = (
        capo_agent_registry_control.types.association_approval_status._serialize_json(
            value["approval_status"]
        )
    )
    out["approvalStatusReason"] = value["approval_status_reason"]
    return out


def _redact_sensitive(
    value: UpdatePublisherAssociationApprovalStatusRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "approval_status_reason" in value:
        out["approval_status_reason"] = "*** Sensitive Data Redacted ***"
    return out
