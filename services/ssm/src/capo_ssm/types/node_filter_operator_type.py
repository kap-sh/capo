"""Generated from Smithy shape ``com.amazonaws.ssm#NodeFilterOperatorType``."""

from typing import Literal, TypeAlias

NodeFilterOperatorType: TypeAlias = Literal[
    "Equal",
    "NotEqual",
    "BeginWith",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NodeFilterOperatorType) -> str:
    return value
