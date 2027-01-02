"""Generated from Smithy shape ``com.amazonaws.sagemaker#Operator``."""

from typing import Literal, TypeAlias

Operator: TypeAlias = Literal[
    "Equals",
    "NotEquals",
    "GreaterThan",
    "GreaterThanOrEqualTo",
    "LessThan",
    "LessThanOrEqualTo",
    "Contains",
    "Exists",
    "NotExists",
    "In",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Operator) -> str:
    return value
