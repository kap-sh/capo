"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyTestCaseIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_test_case_id

AutomatedReasoningPolicyTestCaseIdList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_test_case_id.AutomatedReasoningPolicyTestCaseId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutomatedReasoningPolicyTestCaseIdList) -> list:
    return list(value)
