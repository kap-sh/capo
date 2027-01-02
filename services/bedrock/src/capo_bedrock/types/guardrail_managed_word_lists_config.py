"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailManagedWordListsConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_managed_words_config

GuardrailManagedWordListsConfig: TypeAlias = list[
    "capo_bedrock.types.guardrail_managed_words_config.GuardrailManagedWordsConfig"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailManagedWordListsConfig) -> list:
    import capo_bedrock.types.guardrail_managed_words_config

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.guardrail_managed_words_config._serialize_json(item)
        )
    return out


def _redact_sensitive(value: GuardrailManagedWordListsConfig) -> list[Any]:
    import capo_bedrock.types.guardrail_managed_words_config

    return [
        capo_bedrock.types.guardrail_managed_words_config._redact_sensitive(item)
        for item in value
    ]
