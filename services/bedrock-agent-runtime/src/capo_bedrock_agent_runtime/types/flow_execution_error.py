"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowExecutionError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_execution_error_type
    import capo_bedrock_agent_runtime.types.node_name


class FlowExecutionError(TypedDict, closed=True):
    node_name: NotRequired["capo_bedrock_agent_runtime.types.node_name.NodeName"]
    """<p>The name of the node in the flow where the error occurred (if applicable).</p>"""
    error: NotRequired[
        "capo_bedrock_agent_runtime.types.flow_execution_error_type.FlowExecutionErrorType"
    ]
    """<p>The error code for the type of error that occurred.</p>"""
    message: NotRequired["str"]
    """<p>A descriptive message that provides details about the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowExecutionError:
    out: FlowExecutionError = {}  # type: ignore[typeddict-item]
    if data.get("nodeName") is not None:
        out["node_name"] = data["nodeName"]
    if data.get("error") is not None:
        import capo_bedrock_agent_runtime.types.flow_execution_error_type

        out["error"] = (
            capo_bedrock_agent_runtime.types.flow_execution_error_type._deserialize_json(
                data["error"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
