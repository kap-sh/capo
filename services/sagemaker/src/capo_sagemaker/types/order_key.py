"""Generated from Smithy shape ``com.amazonaws.sagemaker#OrderKey``."""

from typing import Literal, TypeAlias

OrderKey: TypeAlias = Literal[
    "Ascending",
    "Descending",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrderKey) -> str:
    return value
