"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowExecutionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_execution_error

FlowExecutionErrors: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.flow_execution_error.FlowExecutionError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowExecutionErrors:
    import capo_bedrock_agent_runtime.types.flow_execution_error

    out: FlowExecutionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.flow_execution_error._deserialize_json(
                item
            )
        )
    return out
