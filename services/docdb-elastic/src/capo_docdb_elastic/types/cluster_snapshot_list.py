"""Generated from Smithy shape ``com.amazonaws.docdbelastic#ClusterSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb_elastic.types.cluster_snapshot_in_list

ClusterSnapshotList: TypeAlias = list[
    "capo_docdb_elastic.types.cluster_snapshot_in_list.ClusterSnapshotInList"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ClusterSnapshotList:
    import capo_docdb_elastic.types.cluster_snapshot_in_list

    out: ClusterSnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_docdb_elastic.types.cluster_snapshot_in_list._deserialize_json(item)
        )
    return out
