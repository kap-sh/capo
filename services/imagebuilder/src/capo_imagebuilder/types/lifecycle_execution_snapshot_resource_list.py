"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecutionSnapshotResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_execution_snapshot_resource

LifecycleExecutionSnapshotResourceList: TypeAlias = list[
    "capo_imagebuilder.types.lifecycle_execution_snapshot_resource.LifecycleExecutionSnapshotResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LifecycleExecutionSnapshotResourceList:
    import capo_imagebuilder.types.lifecycle_execution_snapshot_resource

    out: LifecycleExecutionSnapshotResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.lifecycle_execution_snapshot_resource._deserialize_json(
                item
            )
        )
    return out
