"""Generated from Smithy shape ``com.amazonaws.ssm#PatchSet``."""

from typing import Literal, TypeAlias

PatchSet: TypeAlias = Literal[
    "OS",
    "APPLICATION",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PatchSet) -> str:
    return value
