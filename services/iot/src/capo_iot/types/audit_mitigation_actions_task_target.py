"""Generated from Smithy shape ``com.amazonaws.iot#AuditMitigationActionsTaskTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_to_reason_code_filter
    import capo_iot.types.audit_task_id
    import capo_iot.types.finding_ids


class AuditMitigationActionsTaskTarget(TypedDict, closed=True):
    audit_task_id: NotRequired["capo_iot.types.audit_task_id.AuditTaskId"]
    """<p>If the task will apply a mitigation action to findings from a specific audit, this value uniquely identifies the audit.</p>"""
    finding_ids: NotRequired["capo_iot.types.finding_ids.FindingIds"]
    """<p>If the task will apply a mitigation action to one or more listed findings, this value uniquely identifies those findings.</p>"""
    audit_check_to_reason_code_filter: NotRequired[
        "capo_iot.types.audit_check_to_reason_code_filter.AuditCheckToReasonCodeFilter"
    ]
    """<p>Specifies a filter in the form of an audit check and set of reason codes that identify the findings from the audit to which the audit mitigation actions task apply.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuditMitigationActionsTaskTarget) -> dict:
    out: dict = {}
    if "audit_task_id" in value:
        out["auditTaskId"] = value["audit_task_id"]
    if "finding_ids" in value:
        import capo_iot.types.finding_ids

        out["findingIds"] = capo_iot.types.finding_ids._serialize_json(
            value["finding_ids"]
        )
    if "audit_check_to_reason_code_filter" in value:
        import capo_iot.types.audit_check_to_reason_code_filter

        out["auditCheckToReasonCodeFilter"] = (
            capo_iot.types.audit_check_to_reason_code_filter._serialize_json(
                value["audit_check_to_reason_code_filter"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AuditMitigationActionsTaskTarget:
    out: AuditMitigationActionsTaskTarget = {}  # type: ignore[typeddict-item]
    if data.get("auditTaskId") is not None:
        out["audit_task_id"] = data["auditTaskId"]
    if data.get("findingIds") is not None:
        import capo_iot.types.finding_ids

        out["finding_ids"] = capo_iot.types.finding_ids._deserialize_json(
            data["findingIds"]
        )
    if data.get("auditCheckToReasonCodeFilter") is not None:
        import capo_iot.types.audit_check_to_reason_code_filter

        out["audit_check_to_reason_code_filter"] = (
            capo_iot.types.audit_check_to_reason_code_filter._deserialize_json(
                data["auditCheckToReasonCodeFilter"]
            )
        )
    return out
