"""Generated from Smithy shape ``com.amazonaws.bedrock#GetAutomatedReasoningPolicyNextScenarioRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_arn
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_id


class GetAutomatedReasoningPolicyNextScenarioRequest(TypedDict, closed=True):
    policy_arn: (
        "capo_bedrock.types.automated_reasoning_policy_arn.AutomatedReasoningPolicyArn"
    )
    """<p>The Amazon Resource Name (ARN) of the Automated Reasoning policy for which you want to get the next test scenario.</p>"""
    build_workflow_id: "capo_bedrock.types.automated_reasoning_policy_build_workflow_id.AutomatedReasoningPolicyBuildWorkflowId"
    """<p>The unique identifier of the build workflow associated with the test scenarios.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAutomatedReasoningPolicyNextScenarioRequest) -> dict:
    out: dict = {}
    return out
