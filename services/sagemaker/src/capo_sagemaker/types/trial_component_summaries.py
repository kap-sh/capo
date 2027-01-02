"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_summary

TrialComponentSummaries: TypeAlias = list[
    "capo_sagemaker.types.trial_component_summary.TrialComponentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrialComponentSummaries:
    import capo_sagemaker.types.trial_component_summary

    out: TrialComponentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.trial_component_summary._deserialize_aws_json_1_1(item)
        )
    return out
