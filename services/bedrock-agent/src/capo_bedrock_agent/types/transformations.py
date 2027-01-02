"""Generated from Smithy shape ``com.amazonaws.bedrockagent#Transformations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.transformation

Transformations: TypeAlias = list[
    "capo_bedrock_agent.types.transformation.Transformation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: Transformations) -> list:
    import capo_bedrock_agent.types.transformation

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.transformation._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Transformations:
    import capo_bedrock_agent.types.transformation

    out: Transformations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.transformation._deserialize_json(item))
    return out
