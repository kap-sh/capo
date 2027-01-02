"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#NodeInputFields``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.node_input_field

NodeInputFields: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.node_input_field.NodeInputField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeInputFields:
    import capo_bedrock_agent_runtime.types.node_input_field

    out: NodeInputFields = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.node_input_field._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: NodeInputFields) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
