"""Generated from Smithy shape ``com.amazonaws.ssm#InstancePatchStateOperatorType``."""

from typing import Literal, TypeAlias

InstancePatchStateOperatorType: TypeAlias = Literal[
    "Equal",
    "NotEqual",
    "LessThan",
    "GreaterThan",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePatchStateOperatorType) -> str:
    return value
