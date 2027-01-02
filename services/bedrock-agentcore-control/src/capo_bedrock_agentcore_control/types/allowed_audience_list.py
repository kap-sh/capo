"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AllowedAudienceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.allowed_audience

AllowedAudienceList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.allowed_audience.AllowedAudience"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AllowedAudienceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AllowedAudienceList:
    return [item for item in data if item is not None]
