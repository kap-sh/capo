"""Generated from Smithy shape ``com.amazonaws.sagemaker#VariantPropertyType``."""

from typing import Literal, TypeAlias

VariantPropertyType: TypeAlias = Literal[
    "DesiredInstanceCount",
    "DesiredWeight",
    "DataCaptureConfig",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VariantPropertyType) -> str:
    return value
