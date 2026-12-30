"""Generated from Smithy shape ``com.amazonaws.docdb#DBClusterMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.db_cluster_member

DBClusterMemberList: TypeAlias = list[
    "capo_docdb.types.db_cluster_member.DBClusterMember"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> DBClusterMemberList:
    import capo_docdb.types.db_cluster_member

    out: DBClusterMemberList = []
    for child in el.findall("DBClusterMember"):
        out.append(capo_docdb.types.db_cluster_member.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> DBClusterMemberList:
    import capo_docdb.types.db_cluster_member

    out: DBClusterMemberList = []
    for child in parent.findall(tag):
        out.append(capo_docdb.types.db_cluster_member.deserialize_query(child))
    return out
