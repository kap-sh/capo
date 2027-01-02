"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksSensitiveInformationEntityConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_sensitive_information_entity_config

GuardrailChecksSensitiveInformationEntityConfigList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_checks_sensitive_information_entity_config.GuardrailChecksSensitiveInformationEntityConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksSensitiveInformationEntityConfigList) -> list:
    import capo_bedrock_runtime.types.guardrail_checks_sensitive_information_entity_config

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.guardrail_checks_sensitive_information_entity_config._serialize_json(
                item
            )
        )
    return out
