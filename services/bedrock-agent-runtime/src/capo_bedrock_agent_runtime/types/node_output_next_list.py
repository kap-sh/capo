"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#NodeOutputNextList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.node_output_next

NodeOutputNextList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.node_output_next.NodeOutputNext"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NodeOutputNextList:
    import capo_bedrock_agent_runtime.types.node_output_next

    out: NodeOutputNextList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.node_output_next._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: NodeOutputNextList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
