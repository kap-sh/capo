"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyGeneratedTestCaseList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_generated_test_case

AutomatedReasoningPolicyGeneratedTestCaseList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_generated_test_case.AutomatedReasoningPolicyGeneratedTestCase"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyGeneratedTestCaseList:
    import capo_bedrock.types.automated_reasoning_policy_generated_test_case

    out: AutomatedReasoningPolicyGeneratedTestCaseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_generated_test_case._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: AutomatedReasoningPolicyGeneratedTestCaseList,
) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_generated_test_case

    return [
        capo_bedrock.types.automated_reasoning_policy_generated_test_case._redact_sensitive(
            item
        )
        for item in value
    ]
