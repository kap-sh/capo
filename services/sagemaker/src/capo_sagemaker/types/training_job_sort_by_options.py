"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingJobSortByOptions``."""

from typing import Literal, TypeAlias

TrainingJobSortByOptions: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
    "FinalObjectiveMetricValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrainingJobSortByOptions) -> str:
    return value
