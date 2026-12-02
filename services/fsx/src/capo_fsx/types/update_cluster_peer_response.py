"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateClusterPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer


class UpdateClusterPeerResponse(TypedDict, closed=True):
    cluster_peer: NotRequired["capo_fsx.types.cluster_peer.ClusterPeer"]
    """<p>A description of the cluster peer that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateClusterPeerResponse) -> dict:
    out: dict = {}
    if "cluster_peer" in value:
        import capo_fsx.types.cluster_peer

        out["ClusterPeer"] = capo_fsx.types.cluster_peer.serialize_aws_json_1_1(
            value["cluster_peer"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateClusterPeerResponse:
    out: UpdateClusterPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterPeer") is not None:
        import capo_fsx.types.cluster_peer

        out["cluster_peer"] = capo_fsx.types.cluster_peer.deserialize_aws_json_1_1(
            data["ClusterPeer"]
        )
    return out
