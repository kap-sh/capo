"""Generated from Smithy shape ``com.amazonaws.neptune#DBClusterMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.db_cluster_member

DBClusterMemberList: TypeAlias = list[
    "capo_neptune.types.db_cluster_member.DBClusterMember"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBClusterMemberList:
    import capo_neptune.types.db_cluster_member

    out: DBClusterMemberList = []
    for child in el.findall("DBClusterMember"):
        out.append(capo_neptune.types.db_cluster_member._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBClusterMemberList:
    import capo_neptune.types.db_cluster_member

    out: DBClusterMemberList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.db_cluster_member._deserialize_query(child))
    return out
