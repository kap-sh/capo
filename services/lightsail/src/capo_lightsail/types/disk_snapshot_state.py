"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskSnapshotState``."""

from typing import Literal, TypeAlias, cast

DiskSnapshotState: TypeAlias = Literal[
    "pending",
    "completed",
    "error",
    "unknown",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DiskSnapshotState:
    return cast(DiskSnapshotState, data)
