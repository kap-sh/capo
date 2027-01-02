"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_member

DBClusterGroupMemberList: TypeAlias = list[
    "capo_rds.types.db_cluster_group_member.DBClusterGroupMember"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterGroupMemberList:
    import capo_rds.types.db_cluster_group_member

    out: DBClusterGroupMemberList = []
    for child in el.findall("DBClusterGroupMember"):
        out.append(capo_rds.types.db_cluster_group_member._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupMemberList:
    import capo_rds.types.db_cluster_group_member

    out: DBClusterGroupMemberList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group_member._deserialize_query(child))
    return out
