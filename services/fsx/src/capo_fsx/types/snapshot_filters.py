"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_filter

SnapshotFilters: TypeAlias = list["capo_fsx.types.snapshot_filter.SnapshotFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotFilters) -> list:
    import capo_fsx.types.snapshot_filter

    out: list = []
    for item in value:
        out.append(capo_fsx.types.snapshot_filter._serialize_aws_json_1_1(item))
    return out
