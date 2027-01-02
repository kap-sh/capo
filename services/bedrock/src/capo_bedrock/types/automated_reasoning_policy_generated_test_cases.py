"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyGeneratedTestCases``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_generated_test_case_list


class AutomatedReasoningPolicyGeneratedTestCases(TypedDict, closed=True):
    generated_test_cases: "capo_bedrock.types.automated_reasoning_policy_generated_test_case_list.AutomatedReasoningPolicyGeneratedTestCaseList"
    """<p>Represents a collection of generated test cases.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomatedReasoningPolicyGeneratedTestCases:
    out: AutomatedReasoningPolicyGeneratedTestCases = {}  # type: ignore[typeddict-item]
    if data.get("generatedTestCases") is not None:
        import capo_bedrock.types.automated_reasoning_policy_generated_test_case_list

        out["generated_test_cases"] = (
            capo_bedrock.types.automated_reasoning_policy_generated_test_case_list._deserialize_json(
                data["generatedTestCases"]
            )
        )
    else:
        out["generated_test_cases"] = []
    return out


def _redact_sensitive(
    value: AutomatedReasoningPolicyGeneratedTestCases,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "generated_test_cases" in value:
        import capo_bedrock.types.automated_reasoning_policy_generated_test_case_list

        out["generated_test_cases"] = (
            capo_bedrock.types.automated_reasoning_policy_generated_test_case_list._redact_sensitive(
                value["generated_test_cases"]
            )
        )
    return out
