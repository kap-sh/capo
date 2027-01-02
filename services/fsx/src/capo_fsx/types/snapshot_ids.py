"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_id

SnapshotIds: TypeAlias = list["capo_fsx.types.snapshot_id.SnapshotId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotIds) -> list:
    return list(value)
