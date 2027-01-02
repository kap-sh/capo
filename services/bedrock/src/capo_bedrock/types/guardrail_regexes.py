"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailRegexes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_regex

GuardrailRegexes: TypeAlias = list["capo_bedrock.types.guardrail_regex.GuardrailRegex"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailRegexes:
    import capo_bedrock.types.guardrail_regex

    out: GuardrailRegexes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.guardrail_regex._deserialize_json(item))
    return out
