"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_filter

SnapmirrorRelationshipFilters: TypeAlias = list[
    "capo_fsx.types.snapmirror_relationship_filter.SnapmirrorRelationshipFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorRelationshipFilters) -> list:
    import capo_fsx.types.snapmirror_relationship_filter

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.snapmirror_relationship_filter._serialize_aws_json_1_1(item)
        )
    return out
