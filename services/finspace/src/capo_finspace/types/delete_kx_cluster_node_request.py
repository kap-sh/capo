"""Generated from Smithy shape ``com.amazonaws.finspace#DeleteKxClusterNodeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_cluster_name
    import capo_finspace.types.kx_cluster_node_id_string
    import capo_finspace.types.kx_environment_id


class DeleteKxClusterNodeRequest(TypedDict, closed=True):
    environment_id: "capo_finspace.types.kx_environment_id.KxEnvironmentId"
    """<p>A unique identifier for the kdb environment.</p>"""
    cluster_name: "capo_finspace.types.kx_cluster_name.KxClusterName"
    """<p>The name of the cluster, for which you want to delete the nodes.</p>"""
    node_id: "capo_finspace.types.kx_cluster_node_id_string.KxClusterNodeIdString"
    """<p>A unique identifier for the node that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteKxClusterNodeRequest) -> dict:
    out: dict = {}
    return out
