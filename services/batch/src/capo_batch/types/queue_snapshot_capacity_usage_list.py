"""Generated from Smithy shape ``com.amazonaws.batch#QueueSnapshotCapacityUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.queue_snapshot_capacity_usage

QueueSnapshotCapacityUsageList: TypeAlias = list[
    "capo_batch.types.queue_snapshot_capacity_usage.QueueSnapshotCapacityUsage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueSnapshotCapacityUsageList:
    import capo_batch.types.queue_snapshot_capacity_usage

    out: QueueSnapshotCapacityUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.queue_snapshot_capacity_usage._deserialize_json(item)
        )
    return out
