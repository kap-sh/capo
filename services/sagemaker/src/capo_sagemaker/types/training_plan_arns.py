"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_arn

TrainingPlanArns: TypeAlias = list[
    "capo_sagemaker.types.training_plan_arn.TrainingPlanArn"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrainingPlanArns:
    return [item for item in data if item is not None]
