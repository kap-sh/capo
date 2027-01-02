"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeClusterPeersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.cluster_peer_filters
    import capo_fsx.types.cluster_peer_ids
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token


class DescribeClusterPeersRequest(TypedDict, closed=True):
    cluster_peer_ids: NotRequired["capo_fsx.types.cluster_peer_ids.ClusterPeerIds"]
    """<p>The IDs of the cluster peers that you want to retrieve. If you also specify <code>Filters</code>, only cluster peers that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>ClusterPeerNotFound</code> error occurs.</p>"""
    filters: NotRequired["capo_fsx.types.cluster_peer_filters.ClusterPeerFilters"]
    """<p>The filters structure. The supported name is <code>file-system-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeClusterPeersRequest) -> dict:
    out: dict = {}
    if "cluster_peer_ids" in value:
        import capo_fsx.types.cluster_peer_ids

        out["ClusterPeerIds"] = capo_fsx.types.cluster_peer_ids._serialize_aws_json_1_1(
            value["cluster_peer_ids"]
        )
    if "filters" in value:
        import capo_fsx.types.cluster_peer_filters

        out["Filters"] = capo_fsx.types.cluster_peer_filters._serialize_aws_json_1_1(
            value["filters"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
