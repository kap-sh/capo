"""Generated from Smithy shape ``com.amazonaws.sagemaker#BooleanOperator``."""

from typing import Literal, TypeAlias

BooleanOperator: TypeAlias = Literal[
    "And",
    "Or",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BooleanOperator) -> str:
    return value
