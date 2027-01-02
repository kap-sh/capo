"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#StartFlowExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_execution_identifier


class StartFlowExecutionResponse(TypedDict, closed=True):
    execution_arn: NotRequired[
        "capo_bedrock_agent_runtime.types.flow_execution_identifier.FlowExecutionIdentifier"
    ]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the flow execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartFlowExecutionResponse:
    out: StartFlowExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("executionArn") is not None:
        out["execution_arn"] = data["executionArn"]
    return out
