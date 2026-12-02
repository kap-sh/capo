"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorRelationshipFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_filter_value

SnapmirrorRelationshipFilterValues: TypeAlias = list[
    "capo_fsx.types.snapmirror_relationship_filter_value.SnapmirrorRelationshipFilterValue"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorRelationshipFilterValues) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> SnapmirrorRelationshipFilterValues:
    return [item for item in data if item is not None]
