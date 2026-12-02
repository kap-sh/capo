"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotPolicyScope``."""

from typing import Literal, TypeAlias, cast

SnapshotPolicyScope: TypeAlias = Literal[
    "FILESYSTEM",
    "SVM",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPolicyScope) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapshotPolicyScope:
    return cast(SnapshotPolicyScope, data)
