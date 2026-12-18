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
def serialize_json(value: DeleteKxClusterNodeRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteKxClusterNodeRequest:
    out: DeleteKxClusterNodeRequest = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    else:
        out["cluster_name"] = ""
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    else:
        out["node_id"] = ""
    return out
