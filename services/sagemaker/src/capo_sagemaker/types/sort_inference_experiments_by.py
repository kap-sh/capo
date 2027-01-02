"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortInferenceExperimentsBy``."""

from typing import Literal, TypeAlias

SortInferenceExperimentsBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortInferenceExperimentsBy) -> str:
    return value
