"""Generated from Smithy shape ``com.amazonaws.redshift#SecondaryClusterInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.cluster_nodes_list
    import capo_redshift.types.string


class SecondaryClusterInfo(TypedDict, closed=True):
    availability_zone: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the Availability Zone in which the secondary compute unit of the cluster is located.</p>"""
    cluster_nodes: NotRequired[
        "capo_redshift.types.cluster_nodes_list.ClusterNodesList"
    ]
    """<p>The nodes in the secondary compute unit.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SecondaryClusterInfo:
    out: SecondaryClusterInfo = {}  # type: ignore[typeddict-item]
    child_availability_zone = el.find("AvailabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_cluster_nodes = el.find("ClusterNodes")
    if child_cluster_nodes is not None:
        import capo_redshift.types.cluster_nodes_list

        out["cluster_nodes"] = (
            capo_redshift.types.cluster_nodes_list._deserialize_query(
                child_cluster_nodes
            )
        )
    return out
