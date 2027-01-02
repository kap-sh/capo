"""Generated from Smithy shape ``com.amazonaws.finspace#KxAttachedCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_cluster_name
    import capo_finspace.types.kx_cluster_status
    import capo_finspace.types.kx_cluster_type


class KxAttachedCluster(TypedDict, closed=True):
    cluster_name: NotRequired["capo_finspace.types.kx_cluster_name.KxClusterName"]
    """<p>A unique name for the attached cluster.</p>"""
    cluster_type: NotRequired["capo_finspace.types.kx_cluster_type.KxClusterType"]
    """<p>Specifies the type of cluster. The volume for TP and RDB cluster types will be used for TP logs.</p>"""
    cluster_status: NotRequired["capo_finspace.types.kx_cluster_status.KxClusterStatus"]
    """<p>The status of the attached cluster.</p> <ul> <li> <p>PENDING – The cluster is pending creation.</p> </li> <li> <p>CREATING – The cluster creation process is in progress.</p> </li> <li> <p>CREATE_FAILED – The cluster creation process has failed.</p> </li> <li> <p>RUNNING – The cluster creation process is running.</p> </li> <li> <p>UPDATING – The cluster is in the process of being updated.</p> </li> <li> <p>DELETING – The cluster is in the process of being deleted.</p> </li> <li> <p>DELETED – The cluster has been deleted.</p> </li> <li> <p>DELETE_FAILED – The cluster failed to delete.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KxAttachedCluster:
    out: KxAttachedCluster = {}  # type: ignore[typeddict-item]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("clusterType") is not None:
        import capo_finspace.types.kx_cluster_type

        out["cluster_type"] = capo_finspace.types.kx_cluster_type._deserialize_json(
            data["clusterType"]
        )
    if data.get("clusterStatus") is not None:
        import capo_finspace.types.kx_cluster_status

        out["cluster_status"] = capo_finspace.types.kx_cluster_status._deserialize_json(
            data["clusterStatus"]
        )
    return out
