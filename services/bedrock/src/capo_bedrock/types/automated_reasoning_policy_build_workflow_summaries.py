"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyBuildWorkflowSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_summary

AutomatedReasoningPolicyBuildWorkflowSummaries: TypeAlias = list[
    "capo_bedrock.types.automated_reasoning_policy_build_workflow_summary.AutomatedReasoningPolicyBuildWorkflowSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutomatedReasoningPolicyBuildWorkflowSummaries:
    import capo_bedrock.types.automated_reasoning_policy_build_workflow_summary

    out: AutomatedReasoningPolicyBuildWorkflowSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.automated_reasoning_policy_build_workflow_summary._deserialize_json(
                item
            )
        )
    return out
