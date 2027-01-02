"""Generated from Smithy shape ``com.amazonaws.dynamodb#Select``."""

from typing import Literal, TypeAlias

Select: TypeAlias = Literal[
    "ALL_ATTRIBUTES",
    "ALL_PROJECTED_ATTRIBUTES",
    "SPECIFIC_ATTRIBUTES",
    "COUNT",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Select) -> str:
    return value
