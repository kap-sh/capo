"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_snapshot

DBClusterGroupSnapshotList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_snapshot.DBClusterGroupSnapshot"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupSnapshotList:
    import capo_rds.types.db_cluster_group_snapshot

    out: DBClusterGroupSnapshotList = []
    for child in el.findall("DBClusterGroupSnapshot"):
        out.append(capo_rds.types.db_cluster_group_snapshot._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupSnapshotList:
    import capo_rds.types.db_cluster_group_snapshot

    out: DBClusterGroupSnapshotList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group_snapshot._deserialize_query(child))
    return out
