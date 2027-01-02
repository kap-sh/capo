"""Generated from Smithy shape ``com.amazonaws.iot#StartAuditMitigationActionsTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_to_actions_mapping
    import capo_iot.types.audit_mitigation_actions_task_target
    import capo_iot.types.client_request_token
    import capo_iot.types.mitigation_actions_task_id


class StartAuditMitigationActionsTaskRequest(TypedDict, closed=True):
    task_id: "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    """<p>A unique identifier for the task. You can use this identifier to check the status of the task or to cancel it.</p>"""
    target: "capo_iot.types.audit_mitigation_actions_task_target.AuditMitigationActionsTaskTarget"
    """<p>Specifies the audit findings to which the mitigation actions are applied. You can apply them to a type of audit check, to all findings from an audit, or to a specific set of findings.</p>"""
    audit_check_to_actions_mapping: (
        "capo_iot.types.audit_check_to_actions_mapping.AuditCheckToActionsMapping"
    )
    """<p>For an audit check, specifies which mitigation actions to apply. Those actions must be defined in your Amazon Web Services accounts.</p>"""
    client_request_token: "capo_iot.types.client_request_token.ClientRequestToken"
    """<p>Each audit mitigation task must have a unique client request token. If you try to start a new task with the same token as a task that already exists, an exception occurs. If you omit this value, a unique client request token is generated automatically.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartAuditMitigationActionsTaskRequest) -> dict:
    out: dict = {}
    import capo_iot.types.audit_mitigation_actions_task_target

    out["target"] = capo_iot.types.audit_mitigation_actions_task_target._serialize_json(
        value["target"]
    )
    import capo_iot.types.audit_check_to_actions_mapping

    out["auditCheckToActionsMapping"] = (
        capo_iot.types.audit_check_to_actions_mapping._serialize_json(
            value["audit_check_to_actions_mapping"]
        )
    )
    out["clientRequestToken"] = value["client_request_token"]
    return out
