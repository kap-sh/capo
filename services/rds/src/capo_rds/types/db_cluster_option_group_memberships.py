"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterOptionGroupMemberships``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_option_group_status

DBClusterOptionGroupMemberships: TypeAlias = list[
    "capo_rds.types.db_cluster_option_group_status.DBClusterOptionGroupStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterOptionGroupMemberships:
    import capo_rds.types.db_cluster_option_group_status

    out: DBClusterOptionGroupMemberships = []
    for child in el.findall("DBClusterOptionGroup"):
        out.append(
            capo_rds.types.db_cluster_option_group_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> DBClusterOptionGroupMemberships:
    import capo_rds.types.db_cluster_option_group_status

    out: DBClusterOptionGroupMemberships = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.db_cluster_option_group_status._deserialize_query(child)
        )
    return out
