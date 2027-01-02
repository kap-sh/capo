"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#UpdateMode``."""

from typing import Literal, TypeAlias

UpdateMode: TypeAlias = Literal[
    "Overwrite",
    "Merge",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateMode) -> str:
    return value
