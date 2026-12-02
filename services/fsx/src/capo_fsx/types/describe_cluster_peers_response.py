"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeClusterPeersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peers
    import capo_fsx.types.next_token


class DescribeClusterPeersResponse(TypedDict, closed=True):
    cluster_peers: NotRequired["capo_fsx.types.cluster_peers.ClusterPeers"]
    """<p>Describes each cluster peer returned by the <code>DescribeClusterPeers</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeClusterPeersResponse) -> dict:
    out: dict = {}
    if "cluster_peers" in value:
        import capo_fsx.types.cluster_peers

        out["ClusterPeers"] = capo_fsx.types.cluster_peers.serialize_aws_json_1_1(
            value["cluster_peers"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeClusterPeersResponse:
    out: DescribeClusterPeersResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterPeers") is not None:
        import capo_fsx.types.cluster_peers

        out["cluster_peers"] = capo_fsx.types.cluster_peers.deserialize_aws_json_1_1(
            data["ClusterPeers"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
