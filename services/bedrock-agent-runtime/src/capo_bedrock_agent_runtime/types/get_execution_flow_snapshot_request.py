"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GetExecutionFlowSnapshotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_alias_identifier
    import capo_bedrock_agent_runtime.types.flow_execution_identifier
    import capo_bedrock_agent_runtime.types.flow_identifier


class GetExecutionFlowSnapshotRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent_runtime.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow.</p>"""
    flow_alias_identifier: (
        "capo_bedrock_agent_runtime.types.flow_alias_identifier.FlowAliasIdentifier"
    )
    """<p>The unique identifier of the flow alias used for the flow execution.</p>"""
    execution_identifier: "capo_bedrock_agent_runtime.types.flow_execution_identifier.FlowExecutionIdentifier"
    """<p>The unique identifier of the flow execution.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetExecutionFlowSnapshotRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetExecutionFlowSnapshotRequest:
    out: GetExecutionFlowSnapshotRequest = {}  # type: ignore[typeddict-item]
    if data.get("flowIdentifier") is not None:
        out["flow_identifier"] = data["flowIdentifier"]
    else:
        out["flow_identifier"] = ""
    if data.get("flowAliasIdentifier") is not None:
        out["flow_alias_identifier"] = data["flowAliasIdentifier"]
    else:
        out["flow_alias_identifier"] = ""
    if data.get("executionIdentifier") is not None:
        out["execution_identifier"] = data["executionIdentifier"]
    else:
        out["execution_identifier"] = ""
    return out
