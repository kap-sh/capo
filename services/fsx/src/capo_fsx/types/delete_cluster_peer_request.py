"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteClusterPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.cluster_peer_id


class DeleteClusterPeerRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    cluster_peer_id: NotRequired["capo_fsx.types.cluster_peer_id.ClusterPeerId"]
    """<p>The ID of the cluster peer that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteClusterPeerRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "cluster_peer_id" in value:
        out["ClusterPeerId"] = value["cluster_peer_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteClusterPeerRequest:
    out: DeleteClusterPeerRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("ClusterPeerId") is not None:
        out["cluster_peer_id"] = data["ClusterPeerId"]
    return out
