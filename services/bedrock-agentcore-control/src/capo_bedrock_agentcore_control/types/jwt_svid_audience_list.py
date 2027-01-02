"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#JWTSvidAudienceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.jwt_svid_audience

JWTSvidAudienceList: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.jwt_svid_audience.JWTSvidAudience"
]


# --- restJson1 ser/de ---
def _serialize_json(value: JWTSvidAudienceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> JWTSvidAudienceList:
    return [item for item in data if item is not None]
