"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyDisjointedRuleIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_rule_id

AutomatedReasoningPolicyDisjointedRuleIdList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_definition_rule_id.AutomatedReasoningPolicyDefinitionRuleId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyDisjointedRuleIdList:
    return [item for item in data if item is not None]
