"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyFilterName``."""

from typing import Literal, TypeAlias, cast

SnapmirrorPolicyFilterName: TypeAlias = Literal[
    "file-system-id",
    "storage-virtual-machine-id",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorPolicyFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapmirrorPolicyFilterName:
    return cast(SnapmirrorPolicyFilterName, data)
