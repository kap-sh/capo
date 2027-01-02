"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_filter_value

SnapmirrorRelationshipFilterValues: TypeAlias = list[
    "capo_fsx.types.snapmirror_relationship_filter_value.SnapmirrorRelationshipFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorRelationshipFilterValues) -> list:
    return list(value)
