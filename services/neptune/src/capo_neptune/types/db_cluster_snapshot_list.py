"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_snapshot

DBClusterSnapshotList: TypeAlias = list[
    "capo_neptune.types.db_cluster_snapshot.DBClusterSnapshot"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterSnapshotList:
    import capo_neptune.types.db_cluster_snapshot

    out: DBClusterSnapshotList = []
    for child in el.findall("DBClusterSnapshot"):
        out.append(capo_neptune.types.db_cluster_snapshot._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterSnapshotList:
    import capo_neptune.types.db_cluster_snapshot

    out: DBClusterSnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.db_cluster_snapshot._deserialize_query(child))
    return out
