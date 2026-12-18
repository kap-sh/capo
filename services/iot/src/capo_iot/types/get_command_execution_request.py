"""Generated from Smithy shape ``com.amazonaws.iot#GetCommandExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.boolean_wrapper_object
    import capo_iot.types.command_execution_id
    import capo_iot.types.target_arn


class GetCommandExecutionRequest(TypedDict, closed=True):
    execution_id: "capo_iot.types.command_execution_id.CommandExecutionId"
    """<p>The unique identifier for the command execution. This information is returned as a response of the <code>StartCommandExecution</code> API request.</p>"""
    target_arn: "capo_iot.types.target_arn.TargetArn"
    """<p>The Amazon Resource Number (ARN) of the device on which the command execution is being performed.</p>"""
    include_result: NotRequired[
        "capo_iot.types.boolean_wrapper_object.BooleanWrapperObject"
    ]
    """<p>Can be used to specify whether to include the result of the command execution in the <code>GetCommandExecution</code> API response. Your device can use this field to provide additional information about the command execution. You only need to specify this field when using the <code>AWS-IoT</code> namespace.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCommandExecutionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCommandExecutionRequest:
    out: GetCommandExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    else:
        out["execution_id"] = ""
    if data.get("targetArn") is not None:
        out["target_arn"] = data["targetArn"]
    else:
        out["target_arn"] = ""
    if data.get("includeResult") is not None:
        out["include_result"] = data["includeResult"]
    return out
