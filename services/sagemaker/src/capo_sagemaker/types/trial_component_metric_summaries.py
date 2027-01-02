"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrialComponentMetricSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.trial_component_metric_summary

TrialComponentMetricSummaries: TypeAlias = list[
    "capo_sagemaker.types.trial_component_metric_summary.TrialComponentMetricSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrialComponentMetricSummaries:
    import capo_sagemaker.types.trial_component_metric_summary

    out: TrialComponentMetricSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.trial_component_metric_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
