"""Generated from Smithy shape ``com.amazonaws.lightsail#OperationStatus``."""

from typing import Literal, TypeAlias, cast

OperationStatus: TypeAlias = Literal[
    "NotStarted",
    "Started",
    "Failed",
    "Completed",
    "Succeeded",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> OperationStatus:
    return cast(OperationStatus, data)
