"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ApiContentMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.property_parameters

ApiContentMap: TypeAlias = dict[
    "str", "capo_bedrock_agent_runtime.types.property_parameters.PropertyParameters"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApiContentMap:
    out: ApiContentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_agent_runtime.types.property_parameters

        out[key] = (
            capo_bedrock_agent_runtime.types.property_parameters._deserialize_json(
                value
            )
        )
    return out
