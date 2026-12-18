"""Generated from Smithy shape ``com.amazonaws.bedrockagent#PrepareFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_identifier


class PrepareFlowRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrepareFlowRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PrepareFlowRequest:
    out: PrepareFlowRequest = {}  # type: ignore[typeddict-item]
    if data.get("flowIdentifier") is not None:
        out["flow_identifier"] = data["flowIdentifier"]
    else:
        out["flow_identifier"] = ""
    return out
