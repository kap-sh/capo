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
def _deserialize_aws_json_1_1(data: dict) -> DescribeClusterPeersResponse:
    out: DescribeClusterPeersResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClusterPeers") is not None:
        import capo_fsx.types.cluster_peers

        out["cluster_peers"] = capo_fsx.types.cluster_peers._deserialize_aws_json_1_1(
            data["ClusterPeers"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
