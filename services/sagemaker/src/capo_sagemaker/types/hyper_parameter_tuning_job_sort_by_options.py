"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTuningJobSortByOptions``."""

from typing import Literal, TypeAlias

HyperParameterTuningJobSortByOptions: TypeAlias = Literal[
    "Name",
    "Status",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterTuningJobSortByOptions) -> str:
    return value
