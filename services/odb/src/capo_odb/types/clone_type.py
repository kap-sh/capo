"""Generated from Smithy shape ``com.amazonaws.odb#CloneType``."""

from typing import Literal, TypeAlias

CloneType: TypeAlias = Literal[
    "FULL",
    "METADATA",
    "PARTIAL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CloneType) -> str:
    return value
