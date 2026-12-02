"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyScope``."""

from typing import Literal, TypeAlias, cast

SnapmirrorPolicyScope: TypeAlias = Literal[
    "FILESYSTEM",
    "SVM",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorPolicyScope) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapmirrorPolicyScope:
    return cast(SnapmirrorPolicyScope, data)
