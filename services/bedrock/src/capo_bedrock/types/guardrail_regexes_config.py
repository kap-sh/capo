"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailRegexesConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_regex_config

GuardrailRegexesConfig: TypeAlias = list[
    "capo_bedrock.types.guardrail_regex_config.GuardrailRegexConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailRegexesConfig) -> list:
    import capo_bedrock.types.guardrail_regex_config

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.guardrail_regex_config._serialize_json(item))
    return out
