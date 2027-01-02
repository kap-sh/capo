"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyTestList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_test_result

AutomatedReasoningPolicyTestList: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_test_result.AutomatedReasoningPolicyTestResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyTestList:
    import capo_bedrock.types.automated_reasoning_policy_test_result

    out: AutomatedReasoningPolicyTestList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_test_result._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AutomatedReasoningPolicyTestList) -> list[Any]:
    import capo_bedrock.types.automated_reasoning_policy_test_result

    return [
        capo_bedrock.types.automated_reasoning_policy_test_result._redact_sensitive(
            item
        )
        for item in value
    ]
