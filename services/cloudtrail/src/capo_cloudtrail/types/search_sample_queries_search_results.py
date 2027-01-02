"""Generated from Smithy shape ``com.amazonaws.cloudtrail#SearchSampleQueriesSearchResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.search_sample_queries_search_result

SearchSampleQueriesSearchResults: TypeAlias = list[
    "capo_cloudtrail.types.search_sample_queries_search_result.SearchSampleQueriesSearchResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SearchSampleQueriesSearchResults:
    import capo_cloudtrail.types.search_sample_queries_search_result

    out: SearchSampleQueriesSearchResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.search_sample_queries_search_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
