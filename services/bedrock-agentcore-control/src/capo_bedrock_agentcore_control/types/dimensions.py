"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Dimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.dimension_key
    import capo_bedrock_agentcore_control.types.dimension_value

Dimensions: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.dimension_key.DimensionKey",
    "capo_bedrock_agentcore_control.types.dimension_value.DimensionValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Dimensions) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> Dimensions:
    out: Dimensions = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
