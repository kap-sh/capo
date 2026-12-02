"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipState``."""

from typing import Literal, TypeAlias, cast

SnapmirrorRelationshipState: TypeAlias = Literal[
    "UNINITIALIZED",
    "TRANSFERRING",
    "SNAPMIRRORED",
    "PAUSED",
    "BROKEN_OFF",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipState) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapmirrorRelationshipState:
    return cast(SnapmirrorRelationshipState, data)
