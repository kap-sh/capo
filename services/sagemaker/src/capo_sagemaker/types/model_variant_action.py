"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelVariantAction``."""

from typing import Literal, TypeAlias

ModelVariantAction: TypeAlias = Literal[
    "Retain",
    "Remove",
    "Promote",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelVariantAction) -> str:
    return value
