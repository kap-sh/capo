"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailManagedWordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_managed_word

GuardrailManagedWordList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.guardrail_managed_word.GuardrailManagedWord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailManagedWordList:
    import capo_bedrock_agent_runtime.types.guardrail_managed_word

    out: GuardrailManagedWordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.guardrail_managed_word._deserialize_json(
                item
            )
        )
    return out
