"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyFilterName``."""

from typing import Literal, TypeAlias

SnapmirrorPolicyFilterName: TypeAlias = Literal[
    "file-system-id",
    "storage-virtual-machine-id",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorPolicyFilterName) -> str:
    return value
