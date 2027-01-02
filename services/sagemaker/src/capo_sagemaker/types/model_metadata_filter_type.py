"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelMetadataFilterType``."""

from typing import Literal, TypeAlias

ModelMetadataFilterType: TypeAlias = Literal[
    "Domain",
    "Framework",
    "Task",
    "FrameworkVersion",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelMetadataFilterType) -> str:
    return value
