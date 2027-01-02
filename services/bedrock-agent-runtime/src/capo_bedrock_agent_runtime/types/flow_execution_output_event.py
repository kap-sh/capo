"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowExecutionOutputEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.date_timestamp
    import capo_bedrock_agent_runtime.types.flow_output_fields
    import capo_bedrock_agent_runtime.types.node_name


class FlowExecutionOutputEvent(TypedDict, closed=True):
    node_name: "capo_bedrock_agent_runtime.types.node_name.NodeName"
    """<p>The name of the node that produces the outputs.</p>"""
    timestamp: "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the outputs are produced.</p>"""
    fields: "capo_bedrock_agent_runtime.types.flow_output_fields.FlowOutputFields"
    """<p>A list of output fields produced by the flow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowExecutionOutputEvent:
    out: FlowExecutionOutputEvent = {}  # type: ignore[typeddict-item]
    if data.get("nodeName") is not None:
        out["node_name"] = data["nodeName"]
    else:
        out["node_name"] = ""
    if data.get("timestamp") is not None:
        import capo_bedrock_agent_runtime.types.date_timestamp

        out["timestamp"] = (
            capo_bedrock_agent_runtime.types.date_timestamp._deserialize_json(
                data["timestamp"]
            )
        )
    else:
        import datetime

        out["timestamp"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("fields") is not None:
        import capo_bedrock_agent_runtime.types.flow_output_fields

        out["fields"] = (
            capo_bedrock_agent_runtime.types.flow_output_fields._deserialize_json(
                data["fields"]
            )
        )
    else:
        out["fields"] = []
    return out
