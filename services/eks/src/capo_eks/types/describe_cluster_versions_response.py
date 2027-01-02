"""Generated from Smithy shape ``com.amazonaws.eks#DescribeClusterVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.cluster_version_list
    import capo_eks.types.string


class DescribeClusterVersionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>Pagination token for the next set of results.</p>"""
    cluster_versions: NotRequired[
        "capo_eks.types.cluster_version_list.ClusterVersionList"
    ]
    """<p>List of cluster version information objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeClusterVersionsResponse:
    out: DescribeClusterVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("clusterVersions") is not None:
        import capo_eks.types.cluster_version_list

        out["cluster_versions"] = capo_eks.types.cluster_version_list._deserialize_json(
            data["clusterVersions"]
        )
    return out
