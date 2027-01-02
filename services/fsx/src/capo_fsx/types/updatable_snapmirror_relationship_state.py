"""Generated from Smithy shape ``com.amazonaws.fsx#UpdatableSnapmirrorRelationshipState``."""

from typing import Literal, TypeAlias

UpdatableSnapmirrorRelationshipState: TypeAlias = Literal[
    "SNAPMIRRORED",
    "PAUSED",
    "BROKEN_OFF",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdatableSnapmirrorRelationshipState) -> str:
    return value
