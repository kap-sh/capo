"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentSimpleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_simple_summary

TrialComponentSimpleSummaries: TypeAlias = list[
    "capo_sagemaker.types.trial_component_simple_summary.TrialComponentSimpleSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrialComponentSimpleSummaries:
    import capo_sagemaker.types.trial_component_simple_summary

    out: TrialComponentSimpleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.trial_component_simple_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
