"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationships``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship

SnapmirrorRelationships: TypeAlias = list[
    "capo_fsx.types.snapmirror_relationship.SnapmirrorRelationship"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapmirrorRelationships:
    import capo_fsx.types.snapmirror_relationship

    out: SnapmirrorRelationships = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.snapmirror_relationship._deserialize_aws_json_1_1(item)
        )
    return out
