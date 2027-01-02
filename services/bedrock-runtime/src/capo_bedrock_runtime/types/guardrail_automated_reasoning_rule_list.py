"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAutomatedReasoningRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_rule

GuardrailAutomatedReasoningRuleList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_automated_reasoning_rule.GuardrailAutomatedReasoningRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailAutomatedReasoningRuleList:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_rule

    out: GuardrailAutomatedReasoningRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.guardrail_automated_reasoning_rule._deserialize_json(
                item
            )
        )
    return out
