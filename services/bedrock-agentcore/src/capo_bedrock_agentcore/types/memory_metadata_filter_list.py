"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#MemoryMetadataFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.memory_metadata_filter_expression

MemoryMetadataFilterList: TypeAlias = list[
    "capo_bedrock_agentcore.types.memory_metadata_filter_expression.MemoryMetadataFilterExpression"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MemoryMetadataFilterList) -> list:
    import capo_bedrock_agentcore.types.memory_metadata_filter_expression

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore.types.memory_metadata_filter_expression._serialize_json(
                item
            )
        )
    return out
