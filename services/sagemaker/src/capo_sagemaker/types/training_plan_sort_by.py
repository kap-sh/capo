"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanSortBy``."""

from typing import Literal, TypeAlias

TrainingPlanSortBy: TypeAlias = Literal[
    "TrainingPlanName",
    "StartTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingPlanSortBy) -> str:
    return value
