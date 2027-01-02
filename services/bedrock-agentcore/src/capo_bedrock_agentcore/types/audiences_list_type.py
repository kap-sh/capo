"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AudiencesListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.audience_type

AudiencesListType: TypeAlias = list[
    "capo_bedrock_agentcore.types.audience_type.AudienceType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AudiencesListType) -> list:
    return list(value)
