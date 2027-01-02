"""Generated from Smithy shape ``com.amazonaws.ssm#LastResourceDataSyncStatus``."""

from typing import Literal, TypeAlias, cast

LastResourceDataSyncStatus: TypeAlias = Literal[
    "Successful",
    "Failed",
    "InProgress",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> LastResourceDataSyncStatus:
    return cast(LastResourceDataSyncStatus, data)
