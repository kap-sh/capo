"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster

DBClusterList: TypeAlias = list["capo_rds.types.db_cluster.DBCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterList:
    import capo_rds.types.db_cluster

    out: DBClusterList = []
    for child in el.findall("DBCluster"):
        out.append(capo_rds.types.db_cluster._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterList:
    import capo_rds.types.db_cluster

    out: DBClusterList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster._deserialize_query(child))
    return out


def _redact_sensitive(value: DBClusterList) -> list[Any]:
    import capo_rds.types.db_cluster

    return [capo_rds.types.db_cluster._redact_sensitive(item) for item in value]
