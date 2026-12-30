"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group

DBClusterGroupList: TypeAlias = list["capo_rds.types.db_cluster_group.DBClusterGroup"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBClusterGroupList:
    import capo_rds.types.db_cluster_group

    out: DBClusterGroupList = []
    for child in el.findall("DBClusterGroup"):
        out.append(capo_rds.types.db_cluster_group.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupList:
    import capo_rds.types.db_cluster_group

    out: DBClusterGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group.deserialize_query(child))
    return out
