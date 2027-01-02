"""Generated from Smithy shape ``com.amazonaws.dynamodb#ConditionalOperator``."""

from typing import Literal, TypeAlias

ConditionalOperator: TypeAlias = Literal[
    "AND",
    "OR",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConditionalOperator) -> str:
    return value
