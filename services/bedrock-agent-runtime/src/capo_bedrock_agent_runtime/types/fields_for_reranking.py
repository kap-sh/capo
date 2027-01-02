"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FieldsForReranking``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.field_for_reranking

FieldsForReranking: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.field_for_reranking.FieldForReranking"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldsForReranking) -> list:
    import capo_bedrock_agent_runtime.types.field_for_reranking

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent_runtime.types.field_for_reranking._serialize_json(item)
        )
    return out
