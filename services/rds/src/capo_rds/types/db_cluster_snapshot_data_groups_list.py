"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterSnapshotDataGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_snapshot_data_group

DBClusterSnapshotDataGroupsList: TypeAlias = list[
    "capo_rds.types.db_cluster_snapshot_data_group.DBClusterSnapshotDataGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterSnapshotDataGroupsList:
    import capo_rds.types.db_cluster_snapshot_data_group

    out: DBClusterSnapshotDataGroupsList = []
    for child in el.findall("DBClusterSnapshotDataGroup"):
        out.append(
            capo_rds.types.db_cluster_snapshot_data_group._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterSnapshotDataGroupsList:
    import capo_rds.types.db_cluster_snapshot_data_group

    out: DBClusterSnapshotDataGroupsList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_snapshot_data_group._deserialize_query(child)
        )
    return out
