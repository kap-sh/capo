"""Generated from Smithy shape ``com.amazonaws.dynamodb#AttributeAction``."""

from typing import Literal, TypeAlias

AttributeAction: TypeAlias = Literal[
    "ADD",
    "PUT",
    "DELETE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AttributeAction) -> str:
    return value
