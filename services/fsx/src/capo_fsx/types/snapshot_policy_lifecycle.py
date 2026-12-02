"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyLifecycle``."""

from typing import Literal, TypeAlias, cast

SnapshotPolicyLifecycle: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPolicyLifecycle) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapshotPolicyLifecycle:
    return cast(SnapshotPolicyLifecycle, data)
