"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterNodesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_node

ClusterNodesList: TypeAlias = list["capo_redshift.types.cluster_node.ClusterNode"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterNodesList:
    import capo_redshift.types.cluster_node

    out: ClusterNodesList = []
    for child in el.findall("member"):
        out.append(capo_redshift.types.cluster_node._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterNodesList:
    import capo_redshift.types.cluster_node

    out: ClusterNodesList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster_node._deserialize_query(child))
    return out
