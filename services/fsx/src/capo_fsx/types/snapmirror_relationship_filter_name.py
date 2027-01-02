"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilterName``."""

from typing import Literal, TypeAlias

SnapmirrorRelationshipFilterName: TypeAlias = Literal[
    "file-system-id",
    "destination-volume-id",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorRelationshipFilterName) -> str:
    return value
