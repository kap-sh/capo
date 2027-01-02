"""Generated from Smithy shape ``com.amazonaws.bedrock#DeleteAutomatedReasoningPolicyTestCaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_arn
    import capo_bedrock.types.automated_reasoning_policy_test_case_id
    import capo_bedrock.types.timestamp


class DeleteAutomatedReasoningPolicyTestCaseRequest(TypedDict, closed=True):
    policy_arn: (
        "capo_bedrock.types.automated_reasoning_policy_arn.AutomatedReasoningPolicyArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Automated Reasoning policy that contains the test.</p>"""
    test_case_id: "capo_bedrock.types.automated_reasoning_policy_test_case_id.AutomatedReasoningPolicyTestCaseId"
    """<p>The unique identifier of the test to delete.</p>"""
    last_updated_at: "capo_bedrock.types.timestamp.Timestamp"
    """<p>The timestamp when the test was last updated. This is used as a concurrency token to prevent conflicting modifications.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAutomatedReasoningPolicyTestCaseRequest) -> dict:
    out: dict = {}
    return out
