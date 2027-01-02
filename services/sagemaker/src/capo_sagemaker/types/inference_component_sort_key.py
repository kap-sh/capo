"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentSortKey``."""

from typing import Literal, TypeAlias

InferenceComponentSortKey: TypeAlias = Literal[
    "Name",
    "CreationTime",
    "Status",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceComponentSortKey) -> str:
    return value
