"""Generated from Smithy shape ``com.amazonaws.odb#UpdateAction``."""

from typing import Literal, TypeAlias

UpdateAction: TypeAlias = Literal[
    "ROLLING_APPLY",
    "NON_ROLLING_APPLY",
    "PRECHECK",
    "ROLLBACK",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateAction) -> str:
    return value
