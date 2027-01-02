"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanFilterName``."""

from typing import Literal, TypeAlias

TrainingPlanFilterName: TypeAlias = Literal["Status",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingPlanFilterName) -> str:
    return value
