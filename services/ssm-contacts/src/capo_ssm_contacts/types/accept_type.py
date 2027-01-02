"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#AcceptType``."""

from typing import Literal, TypeAlias

AcceptType: TypeAlias = Literal[
    "DELIVERED",
    "READ",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcceptType) -> str:
    return value
