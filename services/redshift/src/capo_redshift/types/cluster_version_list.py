"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_version

ClusterVersionList: TypeAlias = list[
    "capo_redshift.types.cluster_version.ClusterVersion"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterVersionList:
    import capo_redshift.types.cluster_version

    out: ClusterVersionList = []
    for child in el.findall("ClusterVersion"):
        out.append(capo_redshift.types.cluster_version._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterVersionList:
    import capo_redshift.types.cluster_version

    out: ClusterVersionList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster_version._deserialize_query(child))
    return out
