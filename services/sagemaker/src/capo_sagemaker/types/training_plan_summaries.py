"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_summary

TrainingPlanSummaries: TypeAlias = list[
    "capo_sagemaker.types.training_plan_summary.TrainingPlanSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrainingPlanSummaries:
    import capo_sagemaker.types.training_plan_summary

    out: TrainingPlanSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.training_plan_summary._deserialize_aws_json_1_1(item)
        )
    return out
