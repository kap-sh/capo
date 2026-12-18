"""Generated from Smithy shape ``com.amazonaws.eks#DescribeClusterVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.cluster_version_status
    import capo_eks.types.describe_cluster_version_max_results
    import capo_eks.types.string
    import capo_eks.types.string_list
    import capo_eks.types.version_status


class DescribeClusterVersionsRequest(TypedDict, closed=True):
    cluster_type: NotRequired["capo_eks.types.string.String"]
    """<p>The type of cluster to filter versions by.</p>"""
    max_results: NotRequired[
        "capo_eks.types.describe_cluster_version_max_results.DescribeClusterVersionMaxResults"
    ]
    """<p>Maximum number of results to return.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>Pagination token for the next set of results.</p>"""
    default_only: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Filter to show only default versions.</p>"""
    include_all: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>Include all available versions in the response.</p>"""
    cluster_versions: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>List of specific cluster versions to describe.</p>"""
    status: NotRequired["capo_eks.types.cluster_version_status.ClusterVersionStatus"]
    """<important> <p>This field is deprecated. Use <code>versionStatus</code> instead, as that field matches for input and output of this action.</p> </important> <p>Filter versions by their current status.</p>"""
    version_status: NotRequired["capo_eks.types.version_status.VersionStatus"]
    """<p>Filter versions by their current status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeClusterVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeClusterVersionsRequest:
    out: DescribeClusterVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("clusterType") is not None:
        out["cluster_type"] = data["clusterType"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("defaultOnly") is not None:
        out["default_only"] = data["defaultOnly"]
    if data.get("includeAll") is not None:
        out["include_all"] = data["includeAll"]
    if data.get("clusterVersions") is not None:
        import capo_eks.types.string_list

        out["cluster_versions"] = capo_eks.types.string_list.deserialize_json(
            data["clusterVersions"]
        )
    if data.get("status") is not None:
        import capo_eks.types.cluster_version_status

        out["status"] = capo_eks.types.cluster_version_status.deserialize_json(
            data["status"]
        )
    if data.get("versionStatus") is not None:
        import capo_eks.types.version_status

        out["version_status"] = capo_eks.types.version_status.deserialize_json(
            data["versionStatus"]
        )
    return out
