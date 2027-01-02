"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#VariantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.variant

VariantList: TypeAlias = list["capo_bedrock_agentcore.types.variant.Variant"]


# --- restJson1 ser/de ---
def _serialize_json(value: VariantList) -> list:
    import capo_bedrock_agentcore.types.variant

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.variant._serialize_json(item))
    return out


def _deserialize_json(data: list) -> VariantList:
    import capo_bedrock_agentcore.types.variant

    out: VariantList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore.types.variant._deserialize_json(item))
    return out
