"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_id

SnapmirrorRelationshipIds: TypeAlias = list[
    "capo_fsx.types.snapmirror_relationship_id.SnapmirrorRelationshipId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorRelationshipIds) -> list:
    return list(value)
