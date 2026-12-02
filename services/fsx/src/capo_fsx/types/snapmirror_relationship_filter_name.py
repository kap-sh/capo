"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilterName``."""

from typing import Literal, TypeAlias, cast

SnapmirrorRelationshipFilterName: TypeAlias = Literal[
    "file-system-id",
    "destination-volume-id",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipFilterName) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> SnapmirrorRelationshipFilterName:
    return cast(SnapmirrorRelationshipFilterName, data)
