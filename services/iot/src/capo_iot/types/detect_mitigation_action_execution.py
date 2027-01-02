"""Generated from Smithy shape ``com.amazonaws.iot#DetectMitigationActionExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_action_execution_error_code
    import capo_iot.types.detect_mitigation_action_execution_status
    import capo_iot.types.device_defender_thing_name
    import capo_iot.types.error_message
    import capo_iot.types.mitigation_action_name
    import capo_iot.types.mitigation_actions_task_id
    import capo_iot.types.timestamp
    import capo_iot.types.violation_id


class DetectMitigationActionExecution(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_iot.types.mitigation_actions_task_id.MitigationActionsTaskId"
    ]
    """<p> The unique identifier of the task. </p>"""
    violation_id: NotRequired["capo_iot.types.violation_id.ViolationId"]
    """<p> The unique identifier of the violation. </p>"""
    action_name: NotRequired[
        "capo_iot.types.mitigation_action_name.MitigationActionName"
    ]
    """<p> The friendly name that uniquely identifies the mitigation action. </p>"""
    thing_name: NotRequired[
        "capo_iot.types.device_defender_thing_name.DeviceDefenderThingName"
    ]
    """<p> The name of the thing. </p>"""
    execution_start_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The date a mitigation action was started. </p>"""
    execution_end_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The date a mitigation action ended. </p>"""
    status: NotRequired[
        "capo_iot.types.detect_mitigation_action_execution_status.DetectMitigationActionExecutionStatus"
    ]
    """<p> The status of a mitigation action. </p>"""
    error_code: NotRequired[
        "capo_iot.types.detect_mitigation_action_execution_error_code.DetectMitigationActionExecutionErrorCode"
    ]
    """<p> The error code of a mitigation action. </p>"""
    message: NotRequired["capo_iot.types.error_message.ErrorMessage"]
    """<p> The message of a mitigation action. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectMitigationActionExecution:
    out: DetectMitigationActionExecution = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("violationId") is not None:
        out["violation_id"] = data["violationId"]
    if data.get("actionName") is not None:
        out["action_name"] = data["actionName"]
    if data.get("thingName") is not None:
        out["thing_name"] = data["thingName"]
    if data.get("executionStartDate") is not None:
        import capo_iot.types.timestamp

        out["execution_start_date"] = capo_iot.types.timestamp._deserialize_json(
            data["executionStartDate"]
        )
    if data.get("executionEndDate") is not None:
        import capo_iot.types.timestamp

        out["execution_end_date"] = capo_iot.types.timestamp._deserialize_json(
            data["executionEndDate"]
        )
    if data.get("status") is not None:
        import capo_iot.types.detect_mitigation_action_execution_status

        out["status"] = (
            capo_iot.types.detect_mitigation_action_execution_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
