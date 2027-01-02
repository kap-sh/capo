"""Generated from Smithy shape ``com.amazonaws.cloudtrail#SearchSampleQueriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.pagination_token
    import capo_cloudtrail.types.search_sample_queries_search_results


class SearchSampleQueriesResponse(TypedDict, closed=True):
    search_results: NotRequired[
        "capo_cloudtrail.types.search_sample_queries_search_results.SearchSampleQueriesSearchResults"
    ]
    """<p> A list of objects containing the search results ordered from most relevant to least relevant. </p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p> A token you can use to get the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchSampleQueriesResponse:
    out: SearchSampleQueriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SearchResults") is not None:
        import capo_cloudtrail.types.search_sample_queries_search_results

        out["search_results"] = (
            capo_cloudtrail.types.search_sample_queries_search_results._deserialize_aws_json_1_1(
                data["SearchResults"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
