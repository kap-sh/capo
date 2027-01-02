"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ContentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.parameters

ContentMap: TypeAlias = dict[
    "str", "capo_bedrock_agent_runtime.types.parameters.Parameters"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContentMap:
    out: ContentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agent_runtime.types.parameters

        out[key] = capo_bedrock_agent_runtime.types.parameters._deserialize_json(value)
    return out
