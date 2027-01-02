"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomClaimValidationsType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_claim_validation_type

CustomClaimValidationsType: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.custom_claim_validation_type.CustomClaimValidationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CustomClaimValidationsType) -> list:
    import capo_bedrock_agentcore_control.types.custom_claim_validation_type

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.custom_claim_validation_type._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> CustomClaimValidationsType:
    import capo_bedrock_agentcore_control.types.custom_claim_validation_type

    out: CustomClaimValidationsType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.custom_claim_validation_type._deserialize_json(
                item
            )
        )
    return out
