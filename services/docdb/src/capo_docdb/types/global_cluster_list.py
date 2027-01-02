"""Generated from Smithy shape ``com.amazonaws.docdb#GlobalClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_docdb._protocol.xml import Element

if TYPE_CHECKING:
    import capo_docdb.types.global_cluster

GlobalClusterList: TypeAlias = list["capo_docdb.types.global_cluster.GlobalCluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GlobalClusterList:
    import capo_docdb.types.global_cluster

    out: GlobalClusterList = []
    for child in el.findall("GlobalClusterMember"):
        out.append(capo_docdb.types.global_cluster._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> GlobalClusterList:
    import capo_docdb.types.global_cluster

    out: GlobalClusterList = []
    for child in parent.findall(tag):
        out.append(capo_docdb.types.global_cluster._deserialize_query(child))
    return out
