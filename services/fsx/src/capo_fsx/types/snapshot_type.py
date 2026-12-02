"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotType``."""

from typing import Literal, TypeAlias, cast

SnapshotType: TypeAlias = Literal[
    "ONTAP",
    "OPENZFS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapshotType:
    return cast(SnapshotType, data)
