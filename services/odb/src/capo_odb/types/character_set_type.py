"""Generated from Smithy shape ``com.amazonaws.odb#characterSetType``."""

from typing import Literal, TypeAlias

characterSetType: TypeAlias = Literal[
    "DATABASE",
    "NATIONAL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: characterSetType) -> str:
    return value
