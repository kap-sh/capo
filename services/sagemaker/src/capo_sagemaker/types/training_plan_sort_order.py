"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanSortOrder``."""

from typing import Literal, TypeAlias

TrainingPlanSortOrder: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingPlanSortOrder) -> str:
    return value
