"""Generated from Smithy shape ``com.amazonaws.iot#AuditMitigationActionExecutionMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_mitigation_actions_execution_status
    import capo_iot.types.error_code
    import capo_iot.types.error_message
    import capo_iot.types.finding_id
    import capo_iot.types.mitigation_action_id
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.mitigation_actions_task_id
    import capo_iot.types.timestamp


class AuditMitigationActionExecutionMetadata(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    ]
    """<p>The unique identifier for the task that applies the mitigation action.</p>"""
    finding_id: NotRequired["capo_iot.types.finding_id.FindingId"]
    """<p>The unique identifier for the findings to which the task and associated mitigation action are applied.</p>"""
    action_name: NotRequired[
        "capo_iot.types.mitigation_action_name.MitigationActionName"
    ]
    """<p>The friendly name of the mitigation action being applied by the task.</p>"""
    action_id: NotRequired["capo_iot.types.mitigation_action_id.MitigationActionId"]
    """<p>The unique identifier for the mitigation action being applied by the task.</p>"""
    status: NotRequired[
        "capo_iot.types.audit_mitigation_actions_execution_status.AuditMitigationActionsExecutionStatus"
    ]
    """<p>The current status of the task being executed.</p>"""
    start_time: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time when the task was started.</p>"""
    end_time: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p>The date and time when the task was completed or canceled. Blank if the task is still running.</p>"""
    error_code: NotRequired["capo_iot.types.error_code.ErrorCode"]
    """<p>If an error occurred, the code that indicates which type of error occurred.</p>"""
    message: NotRequired["capo_iot.types.error_message.ErrorMessage"]
    """<p>If an error occurred, a message that describes the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AuditMitigationActionExecutionMetadata:
    out: AuditMitigationActionExecutionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("actionId") is not None:
        out["action_id"] = data["actionId"]
    if data.get("status") is not None:
        import capo_iot.types.audit_mitigation_actions_execution_status

        out["status"] = (
            capo_iot.types.audit_mitigation_actions_execution_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("startTime") is not None:
        import capo_iot.types.timestamp

        out["start_time"] = capo_iot.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_iot.types.timestamp

        out["end_time"] = capo_iot.types.timestamp._deserialize_json(data["endTime"])
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
