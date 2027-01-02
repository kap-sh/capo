"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowExecutionEvents``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_execution_event

FlowExecutionEvents: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.flow_execution_event.FlowExecutionEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowExecutionEvents:
    import capo_bedrock_agent_runtime.types.flow_execution_event

    out: FlowExecutionEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.flow_execution_event._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: FlowExecutionEvents) -> list[Any]:
    import capo_bedrock_agent_runtime.types.flow_execution_event

    return [
        capo_bedrock_agent_runtime.types.flow_execution_event._redact_sensitive(item)
        for item in value
    ]
