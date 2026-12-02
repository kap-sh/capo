"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipLifecycle``."""

from typing import Literal, TypeAlias, cast

SnapmirrorRelationshipLifecycle: TypeAlias = Literal[
    "CREATING",
    "CREATED",
    "DELETING",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipLifecycle) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapmirrorRelationshipLifecycle:
    return cast(SnapmirrorRelationshipLifecycle, data)
