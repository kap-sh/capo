"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GenerationErrorDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.generation_error_detail

GenerationErrorDetailsList: TypeAlias = list[
    "capo_bedrock_agentcore.types.generation_error_detail.GenerationErrorDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GenerationErrorDetailsList:
    import capo_bedrock_agentcore.types.generation_error_detail

    out: GenerationErrorDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore.types.generation_error_detail._deserialize_json(item)
        )
    return out
