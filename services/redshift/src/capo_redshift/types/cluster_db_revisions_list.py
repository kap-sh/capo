"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterDbRevisionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_db_revision

ClusterDbRevisionsList: TypeAlias = list[
    "capo_redshift.types.cluster_db_revision.ClusterDbRevision"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ClusterDbRevisionsList:
    import capo_redshift.types.cluster_db_revision

    out: ClusterDbRevisionsList = []
    for child in el.findall("ClusterDbRevision"):
        out.append(capo_redshift.types.cluster_db_revision._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ClusterDbRevisionsList:
    import capo_redshift.types.cluster_db_revision

    out: ClusterDbRevisionsList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster_db_revision._deserialize_query(child))
    return out
