"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterBacktrackList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_backtrack

DBClusterBacktrackList: TypeAlias = list[
    "capo_rds.types.db_cluster_backtrack.DBClusterBacktrack"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterBacktrackList:
    import capo_rds.types.db_cluster_backtrack

    out: DBClusterBacktrackList = []
    for child in el.findall("DBClusterBacktrack"):
        out.append(capo_rds.types.db_cluster_backtrack._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterBacktrackList:
    import capo_rds.types.db_cluster_backtrack

    out: DBClusterBacktrackList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_backtrack._deserialize_query(child))
    return out
