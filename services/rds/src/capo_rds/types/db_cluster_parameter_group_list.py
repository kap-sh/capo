"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterParameterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_parameter_group

DBClusterParameterGroupList: TypeAlias = list[
    "capo_rds.types.db_cluster_parameter_group.DBClusterParameterGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterParameterGroupList:
    import capo_rds.types.db_cluster_parameter_group

    out: DBClusterParameterGroupList = []
    for child in el.findall("DBClusterParameterGroup"):
        out.append(capo_rds.types.db_cluster_parameter_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterParameterGroupList:
    import capo_rds.types.db_cluster_parameter_group

    out: DBClusterParameterGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_parameter_group._deserialize_query(child))
    return out
