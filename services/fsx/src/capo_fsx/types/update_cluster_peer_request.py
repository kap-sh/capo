"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateClusterPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.cluster_peer_id
    import capo_fsx.types.peer_addresses
    import capo_fsx.types.peer_cluster_name


class UpdateClusterPeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    cluster_peer_id: NotRequired["capo_fsx.types.cluster_peer_id.ClusterPeerId"]
    """<p>The ID of the cluster peer that you want to update.</p>"""
    peer_cluster_name: NotRequired["capo_fsx.types.peer_cluster_name.PeerClusterName"]
    """<p>Specifies the name that the file system uses to identify the peer cluster.</p>"""
    peer_addresses: NotRequired["capo_fsx.types.peer_addresses.PeerAddresses"]
    """<p>Specifies the IP addresses of the intercluster logical interfaces (LIFs) on the peer cluster. The addresses that you specify replace the existing peer addresses.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateClusterPeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "cluster_peer_id" in value:
        out["ClusterPeerId"] = value["cluster_peer_id"]
    if "peer_cluster_name" in value:
        out["PeerClusterName"] = value["peer_cluster_name"]
    if "peer_addresses" in value:
        import capo_fsx.types.peer_addresses

        out["PeerAddresses"] = capo_fsx.types.peer_addresses.serialize_aws_json_1_1(
            value["peer_addresses"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateClusterPeerRequest:
    out: UpdateClusterPeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("ClusterPeerId") is not None:
        out["cluster_peer_id"] = data["ClusterPeerId"]
    if data.get("PeerClusterName") is not None:
        out["peer_cluster_name"] = data["PeerClusterName"]
    if data.get("PeerAddresses") is not None:
        import capo_fsx.types.peer_addresses

        out["peer_addresses"] = capo_fsx.types.peer_addresses.deserialize_aws_json_1_1(
            data["PeerAddresses"]
        )
    return out
