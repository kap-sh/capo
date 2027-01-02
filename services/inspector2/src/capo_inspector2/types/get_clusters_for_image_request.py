"""Generated from Smithy shape ``com.amazonaws.inspector2#GetClustersForImageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cluster_for_image_filter_criteria
    import capo_inspector2.types.get_clusters_for_image_next_token


class GetClustersForImageRequest(TypedDict, closed=True):
    filter: "capo_inspector2.types.cluster_for_image_filter_criteria.ClusterForImageFilterCriteria"
    """<p>The resource Id for the Amazon ECR image.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to be returned in a single page of results.</p>"""
    next_token: NotRequired[
        "capo_inspector2.types.get_clusters_for_image_next_token.GetClustersForImageNextToken"
    ]
    """<p>The pagination token from a previous request used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetClustersForImageRequest) -> dict:
    out: dict = {}
    import capo_inspector2.types.cluster_for_image_filter_criteria

    out["filter"] = (
        capo_inspector2.types.cluster_for_image_filter_criteria._serialize_json(
            value["filter"]
        )
    )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
