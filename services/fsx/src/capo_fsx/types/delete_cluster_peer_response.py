"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteClusterPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_id
    import capo_fsx.types.cluster_peer_lifecycle


class DeleteClusterPeerResponse(TypedDict, closed=True):
    cluster_peer_id: NotRequired["capo_fsx.types.cluster_peer_id.ClusterPeerId"]
    """<p>The ID of the cluster peer that's being deleted.</p>"""
    lifecycle: NotRequired["capo_fsx.types.cluster_peer_lifecycle.ClusterPeerLifecycle"]
    """<p>The lifecycle state of the cluster peer being deleted. If the <code>DeleteClusterPeer</code> operation is successful, this value is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteClusterPeerResponse) -> dict:
    out: dict = {}
    if "cluster_peer_id" in value:
        out["ClusterPeerId"] = value["cluster_peer_id"]
    if "lifecycle" in value:
        import capo_fsx.types.cluster_peer_lifecycle

        out["Lifecycle"] = capo_fsx.types.cluster_peer_lifecycle.serialize_aws_json_1_1(
            value["lifecycle"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteClusterPeerResponse:
    out: DeleteClusterPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterPeerId") is not None:
        out["cluster_peer_id"] = data["ClusterPeerId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.cluster_peer_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.cluster_peer_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
