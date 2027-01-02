"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailPiiEntitiesConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_pii_entity_config

GuardrailPiiEntitiesConfig: TypeAlias = list[
    "capo_bedrock.types.guardrail_pii_entity_config.GuardrailPiiEntityConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailPiiEntitiesConfig) -> list:
    import capo_bedrock.types.guardrail_pii_entity_config

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.guardrail_pii_entity_config._serialize_json(item))
    return out
