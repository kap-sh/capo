"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicySnapshotCopyMode``."""

from typing import Literal, TypeAlias, cast

SnapmirrorPolicySnapshotCopyMode: TypeAlias = Literal[
    "COPY_ALL_SOURCE_SNAPSHOTS",
    "COPY_LATEST_SOURCE_SNAPSHOT",
    "NO_CREATE_SNAPSHOT_ON_SOURCE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorPolicySnapshotCopyMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> SnapmirrorPolicySnapshotCopyMode:
    return cast(SnapmirrorPolicySnapshotCopyMode, data)
