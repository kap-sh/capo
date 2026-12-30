"""Generated from Smithy shape ``com.amazonaws.redshift#ClusterDbRevisionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_db_revision

ClusterDbRevisionsList: TypeAlias = list[
    "capo_redshift.types.cluster_db_revision.ClusterDbRevision"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> ClusterDbRevisionsList:
    import capo_redshift.types.cluster_db_revision

    out: ClusterDbRevisionsList = []
    for child in el.findall("ClusterDbRevision"):
        out.append(capo_redshift.types.cluster_db_revision.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> ClusterDbRevisionsList:
    import capo_redshift.types.cluster_db_revision

    out: ClusterDbRevisionsList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.cluster_db_revision.deserialize_query(child))
    return out
