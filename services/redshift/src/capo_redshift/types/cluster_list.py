"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster

ClusterList: TypeAlias = list["capo_redshift.types.cluster.Cluster"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterList:
    import capo_redshift.types.cluster

    out: ClusterList = []
    for child in el.findall("Cluster"):
        out.append(capo_redshift.types.cluster._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterList:
    import capo_redshift.types.cluster

    out: ClusterList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster._deserialize_query(child))
    return out


def _redact_sensitive(value: ClusterList) -> list[Any]:
    import capo_redshift.types.cluster

    return [capo_redshift.types.cluster._redact_sensitive(item) for item in value]
