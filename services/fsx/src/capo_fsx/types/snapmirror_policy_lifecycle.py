"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyLifecycle``."""

from typing import Literal, TypeAlias, cast

SnapmirrorPolicyLifecycle: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> SnapmirrorPolicyLifecycle:
    return cast(SnapmirrorPolicyLifecycle, data)
