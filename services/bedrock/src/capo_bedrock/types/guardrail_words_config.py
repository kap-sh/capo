"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailWordsConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_word_config

GuardrailWordsConfig: TypeAlias = list[
    "capo_bedrock.types.guardrail_word_config.GuardrailWordConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailWordsConfig) -> list:
    import capo_bedrock.types.guardrail_word_config

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.guardrail_word_config._serialize_json(item))
    return out


def _redact_sensitive(value: GuardrailWordsConfig) -> list[Any]:
    import capo_bedrock.types.guardrail_word_config

    return [
        capo_bedrock.types.guardrail_word_config._redact_sensitive(item)
        for item in value
    ]
