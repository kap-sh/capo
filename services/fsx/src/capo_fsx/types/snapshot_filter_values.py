"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_filter_value

SnapshotFilterValues: TypeAlias = list[
    "capo_fsx.types.snapshot_filter_value.SnapshotFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotFilterValues) -> list:
    return list(value)
