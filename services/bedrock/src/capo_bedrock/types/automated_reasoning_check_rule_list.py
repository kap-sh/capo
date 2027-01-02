"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningCheckRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_check_rule

AutomatedReasoningCheckRuleList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_check_rule.AutomatedReasoningCheckRule"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningCheckRuleList:
    import capo_bedrock.types.automated_reasoning_check_rule

    out: AutomatedReasoningCheckRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_check_rule._deserialize_json(item)
        )
    return out
