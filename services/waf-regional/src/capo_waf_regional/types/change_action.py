"""Generated from Smithy shape ``com.amazonaws.wafregional#ChangeAction``."""

from typing import Literal, TypeAlias

ChangeAction: TypeAlias = Literal[
    "INSERT",
    "DELETE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChangeAction) -> str:
    return value
