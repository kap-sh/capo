"""Generated from Smithy shape ``com.amazonaws.sagemaker#SortTrialComponentsBy``."""

from typing import Literal, TypeAlias

SortTrialComponentsBy: TypeAlias = Literal[
    "Name",
    "CreationTime",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortTrialComponentsBy) -> str:
    return value
