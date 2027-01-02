"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchKnowledgeBasesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.kb_aws_account_id
    import capo_quicksight.types.knowledge_base_search_filters
    import capo_quicksight.types.knowledge_base_sort_by
    import capo_quicksight.types.max_results
    import capo_quicksight.types.next_token


class SearchKnowledgeBasesRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.kb_aws_account_id.KbAwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the knowledge base.</p>"""
    next_token: NotRequired["capo_quicksight.types.next_token.NextToken"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    max_results: NotRequired["capo_quicksight.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    filters: NotRequired[
        "capo_quicksight.types.knowledge_base_search_filters.KnowledgeBaseSearchFilters"
    ]
    """<p>The filters to apply when searching knowledge bases.</p>"""
    sort_by: NotRequired[
        "capo_quicksight.types.knowledge_base_sort_by.KnowledgeBaseSortBy"
    ]
    """<p>The sort configuration for the search results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchKnowledgeBasesRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "filters" in value:
        import capo_quicksight.types.knowledge_base_search_filters

        out["Filters"] = (
            capo_quicksight.types.knowledge_base_search_filters._serialize_json(
                value["filters"]
            )
        )
    if "sort_by" in value:
        import capo_quicksight.types.knowledge_base_sort_by

        out["SortBy"] = capo_quicksight.types.knowledge_base_sort_by._serialize_json(
            value["sort_by"]
        )
    return out
