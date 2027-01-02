"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterStatusInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_status_info

DBClusterStatusInfoList: TypeAlias = list[
    "capo_rds.types.db_cluster_status_info.DBClusterStatusInfo"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterStatusInfoList:
    import capo_rds.types.db_cluster_status_info

    out: DBClusterStatusInfoList = []
    for child in el.findall("DBClusterStatusInfo"):
        out.append(capo_rds.types.db_cluster_status_info._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterStatusInfoList:
    import capo_rds.types.db_cluster_status_info

    out: DBClusterStatusInfoList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_status_info._deserialize_query(child))
    return out
