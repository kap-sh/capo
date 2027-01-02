"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyDisjointRuleSetList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set

AutomatedReasoningPolicyDisjointRuleSetList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set.AutomatedReasoningPolicyDisjointRuleSet"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyDisjointRuleSetList:
    import capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set

    out: AutomatedReasoningPolicyDisjointRuleSetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AutomatedReasoningPolicyDisjointRuleSetList) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set

    return [
        capo_bedrock.types.automated_reasoning_policy_disjoint_rule_set._redact_sensitive(
            item
        )
        for item in value
    ]
