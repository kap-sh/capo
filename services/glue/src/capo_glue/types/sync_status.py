"""Generated from Smithy shape ``com.amazonaws.glue#SyncStatus``."""

from typing import Literal, TypeAlias, cast

SyncStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SyncStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SyncStatus:
    return cast(SyncStatus, data)
