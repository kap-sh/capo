"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemFilterOperator``."""

from typing import Literal, TypeAlias

OpsItemFilterOperator: TypeAlias = Literal[
    "Equal",
    "Contains",
    "GreaterThan",
    "LessThan",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemFilterOperator) -> str:
    return value
