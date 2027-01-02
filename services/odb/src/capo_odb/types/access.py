"""Generated from Smithy shape ``com.amazonaws.odb#Access``."""

from typing import Literal, TypeAlias

Access: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Access) -> str:
    return value
