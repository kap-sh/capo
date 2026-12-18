"""Generated from Smithy shape ``com.amazonaws.bedrock#ListAdvancedPromptOptimizationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.max_results
    import capo_bedrock.types.pagination_token
    import capo_bedrock.types.sort_jobs_by
    import capo_bedrock.types.sort_order


class ListAdvancedPromptOptimizationJobsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_bedrock.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, use this token in a subsequent request to get the next set of results.</p>"""
    sort_by: NotRequired["capo_bedrock.types.sort_jobs_by.SortJobsBy"]
    """<p>The field to sort the results by.</p>"""
    sort_order: NotRequired["capo_bedrock.types.sort_order.SortOrder"]
    """<p>The sort order for the results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAdvancedPromptOptimizationJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAdvancedPromptOptimizationJobsRequest:
    out: ListAdvancedPromptOptimizationJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("sortBy") is not None:
        import capo_bedrock.types.sort_jobs_by

        out["sort_by"] = capo_bedrock.types.sort_jobs_by.deserialize_json(
            data["sortBy"]
        )
    if data.get("sortOrder") is not None:
        import capo_bedrock.types.sort_order

        out["sort_order"] = capo_bedrock.types.sort_order.deserialize_json(
            data["sortOrder"]
        )
    return out
