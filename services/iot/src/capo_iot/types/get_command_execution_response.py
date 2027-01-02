"""Generated from Smithy shape ``com.amazonaws.iot#GetCommandExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.command_arn
    import capo_iot.types.command_execution_id
    import capo_iot.types.command_execution_parameter_map
    import capo_iot.types.command_execution_result_map
    import capo_iot.types.command_execution_status
    import capo_iot.types.command_execution_timeout_in_seconds
    import capo_iot.types.date_type
    import capo_iot.types.status_reason
    import capo_iot.types.target_arn


class GetCommandExecutionResponse(TypedDict, closed=True):
    execution_id: NotRequired["capo_iot.types.command_execution_id.CommandExecutionId"]
    """<p>The unique identifier of the command execution.</p>"""
    command_arn: NotRequired["capo_iot.types.command_arn.CommandArn"]
    """<p>The Amazon Resource Number (ARN) of the command. For example, <code></code>arn:aws:iot:<region>:<accountid>:command/<commandId></p>"""
    target_arn: NotRequired["capo_iot.types.target_arn.TargetArn"]
    """<p>The Amazon Resource Number (ARN) of the device on which the command execution is being performed.</p>"""
    status: NotRequired[
        "capo_iot.types.command_execution_status.CommandExecutionStatus"
    ]
    """<p>The status of the command execution. After your devices receive the command and start performing the operations specified in the command, it can use the <code>UpdateCommandExecution</code> MQTT API to update the status information.</p>"""
    status_reason: NotRequired["capo_iot.types.status_reason.StatusReason"]
    """<p>Your devices can use this parameter to provide additional context about the status of a command execution using a reason code and description.</p>"""
    result: NotRequired[
        "capo_iot.types.command_execution_result_map.CommandExecutionResultMap"
    ]
    """<p>The result value for the current state of the command execution. The status provides information about the progress of the command execution. The device can use the result field to share additional details about the execution such as a return value of a remote function call.</p> <note> <p>If you use the <code>AWS-IoT-FleetWise</code> namespace, then this field is not applicable in the API response.</p> </note>"""
    parameters: NotRequired[
        "capo_iot.types.command_execution_parameter_map.CommandExecutionParameterMap"
    ]
    """<p>The list of parameters that the <code>StartCommandExecution</code> API used when performing the command on the device.</p>"""
    execution_timeout_seconds: NotRequired[
        "capo_iot.types.command_execution_timeout_in_seconds.CommandExecutionTimeoutInSeconds"
    ]
    """<p>Specifies the amount of time in seconds that the device can take to finish a command execution. A timer starts when the command execution is created. If the command execution status is not set to another terminal state before the timer expires, it will automatically update to <code>TIMED_OUT</code>.</p>"""
    created_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command execution was created.</p>"""
    last_updated_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command execution was last updated.</p>"""
    started_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command execution was started.</p>"""
    completed_at: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The timestamp, when the command execution was completed.</p>"""
    time_to_live: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The time to live (TTL) parameter that indicates the duration for which executions will be retained in your account. The default value is six months.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCommandExecutionResponse:
    out: GetCommandExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    if data.get("commandArn") is not None:
        out["command_arn"] = data["commandArn"]
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    if data.get("status") is not None:
        import capo_iot.types.command_execution_status

        out["status"] = capo_iot.types.command_execution_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        import capo_iot.types.status_reason

        out["status_reason"] = capo_iot.types.status_reason._deserialize_json(
            data["statusReason"]
        )
    if data.get("result") is not None:
        import capo_iot.types.command_execution_result_map

        out["result"] = capo_iot.types.command_execution_result_map._deserialize_json(
            data["result"]
        )
    if data.get("parameters") is not None:
        import capo_iot.types.command_execution_parameter_map

        out["parameters"] = (
            capo_iot.types.command_execution_parameter_map._deserialize_json(
                data["parameters"]
            )
        )
    if data.get("executionTimeoutSeconds") is not None:
        out["execution_timeout_seconds"] = data["executionTimeoutSeconds"]
    if data.get("createdAt") is not None:
        import capo_iot.types.date_type

        out["created_at"] = capo_iot.types.date_type._deserialize_json(
            data["createdAt"]
        )
    if data.get("lastUpdatedAt") is not None:
        import capo_iot.types.date_type

        out["last_updated_at"] = capo_iot.types.date_type._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("startedAt") is not None:
        import capo_iot.types.date_type

        out["started_at"] = capo_iot.types.date_type._deserialize_json(
            data["startedAt"]
        )
    if data.get("completedAt") is not None:
        import capo_iot.types.date_type

        out["completed_at"] = capo_iot.types.date_type._deserialize_json(
            data["completedAt"]
        )
    if data.get("timeToLive") is not None:
        import capo_iot.types.date_type

        out["time_to_live"] = capo_iot.types.date_type._deserialize_json(
            data["timeToLive"]
        )
    return out
