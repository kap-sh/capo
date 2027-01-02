"""Generated from Smithy shape ``com.amazonaws.finspace#ListKxClustersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.kx_clusters
    import capo_finspace.types.pagination_token


class ListKxClustersResponse(TypedDict, closed=True):
    kx_cluster_summaries: NotRequired["capo_finspace.types.kx_clusters.KxClusters"]
    """<p>Lists the cluster details.</p>"""
    next_token: NotRequired["capo_finspace.types.pagination_token.PaginationToken"]
    """<p>A token that indicates where a results page should begin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKxClustersResponse:
    out: ListKxClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("kxClusterSummaries") is not None:
        import capo_finspace.types.kx_clusters

        out["kx_cluster_summaries"] = capo_finspace.types.kx_clusters._deserialize_json(
            data["kxClusterSummaries"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
