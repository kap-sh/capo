"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailWordPolicyConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_managed_word_lists_config
    import capo_bedrock.types.guardrail_words_config


class GuardrailWordPolicyConfig(TypedDict, closed=True):
    words_config: NotRequired[
        "capo_bedrock.types.guardrail_words_config.GuardrailWordsConfig"
    ]
    """<p>A list of words to configure for the guardrail.</p>"""
    managed_word_lists_config: NotRequired[
        "capo_bedrock.types.guardrail_managed_word_lists_config.GuardrailManagedWordListsConfig"
    ]
    """<p>A list of managed words to configure for the guardrail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailWordPolicyConfig) -> dict:
    out: dict = {}
    if "words_config" in value:
        import capo_bedrock.types.guardrail_words_config

        out["wordsConfig"] = capo_bedrock.types.guardrail_words_config._serialize_json(
            value["words_config"]
        )
    if "managed_word_lists_config" in value:
        import capo_bedrock.types.guardrail_managed_word_lists_config

        out["managedWordListsConfig"] = (
            capo_bedrock.types.guardrail_managed_word_lists_config._serialize_json(
                value["managed_word_lists_config"]
            )
        )
    return out


def _redact_sensitive(value: GuardrailWordPolicyConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "words_config" in value:
        import capo_bedrock.types.guardrail_words_config

        out["words_config"] = (
            capo_bedrock.types.guardrail_words_config._redact_sensitive(
                value["words_config"]
            )
        )
    if "managed_word_lists_config" in value:
        import capo_bedrock.types.guardrail_managed_word_lists_config

        out["managed_word_lists_config"] = (
            capo_bedrock.types.guardrail_managed_word_lists_config._redact_sensitive(
                value["managed_word_lists_config"]
            )
        )
    return out
