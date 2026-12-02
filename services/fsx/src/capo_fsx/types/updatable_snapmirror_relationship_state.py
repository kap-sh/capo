"""Generated from Smithy shape ``com.amazonaws.fsx#UpdatableSnapmirrorRelationshipState``."""

from typing import Literal, TypeAlias, cast

UpdatableSnapmirrorRelationshipState: TypeAlias = Literal[
    "SNAPMIRRORED",
    "PAUSED",
    "BROKEN_OFF",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdatableSnapmirrorRelationshipState) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> UpdatableSnapmirrorRelationshipState:
    return cast(UpdatableSnapmirrorRelationshipState, data)
