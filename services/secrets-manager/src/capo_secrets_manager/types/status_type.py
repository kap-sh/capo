"""Generated from Smithy shape ``com.amazonaws.secretsmanager#StatusType``."""

from typing import Literal, TypeAlias, cast

StatusType: TypeAlias = Literal[
    "InSync",
    "Failed",
    "InProgress",
    "Pending",
    "Detached",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> StatusType:
    return cast(StatusType, data)
