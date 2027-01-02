"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterRoles``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_role

DBClusterRoles: TypeAlias = list["capo_rds.types.db_cluster_role.DBClusterRole"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterRoles:
    import capo_rds.types.db_cluster_role

    out: DBClusterRoles = []
    for child in el.findall("DBClusterRole"):
        out.append(capo_rds.types.db_cluster_role._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterRoles:
    import capo_rds.types.db_cluster_role

    out: DBClusterRoles = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_role._deserialize_query(child))
    return out
