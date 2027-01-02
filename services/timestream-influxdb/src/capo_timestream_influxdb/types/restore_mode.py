"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#RestoreMode``."""

from typing import Literal, TypeAlias

RestoreMode: TypeAlias = Literal[
    "NEW_RESOURCE",
    "REPLACE_EXISTING",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RestoreMode) -> str:
    return value
