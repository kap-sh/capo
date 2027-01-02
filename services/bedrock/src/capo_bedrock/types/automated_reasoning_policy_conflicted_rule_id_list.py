"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyConflictedRuleIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_definition_rule_id

AutomatedReasoningPolicyConflictedRuleIdList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_definition_rule_id.AutomatedReasoningPolicyDefinitionRuleId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyConflictedRuleIdList:
    return [item for item in data if item is not None]
