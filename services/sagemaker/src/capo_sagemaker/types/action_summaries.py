"""Generated from Smithy shape ``com.amazonaws.sagemaker#ActionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.action_summary

ActionSummaries: TypeAlias = list["capo_sagemaker.types.action_summary.ActionSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ActionSummaries:
    import capo_sagemaker.types.action_summary

    out: ActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.action_summary._deserialize_aws_json_1_1(item))
    return out
