"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupMemberSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_member_snapshot

DBClusterGroupMemberSnapshotList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_member_snapshot.DBClusterGroupMemberSnapshot"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupMemberSnapshotList:
    import capo_rds.types.db_cluster_group_member_snapshot

    out: DBClusterGroupMemberSnapshotList = []
    for child in el.findall("DBClusterGroupMemberSnapshot"):
        out.append(
            capo_rds.types.db_cluster_group_member_snapshot._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterGroupMemberSnapshotList:
    import capo_rds.types.db_cluster_group_member_snapshot

    out: DBClusterGroupMemberSnapshotList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_group_member_snapshot._deserialize_query(child)
        )
    return out
