"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_summary

TrialSummaries: TypeAlias = list["capo_sagemaker.types.trial_summary.TrialSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrialSummaries:
    import capo_sagemaker.types.trial_summary

    out: TrialSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.trial_summary._deserialize_aws_json_1_1(item))
    return out
