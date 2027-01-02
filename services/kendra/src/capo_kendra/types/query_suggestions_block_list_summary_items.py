"""Generated from Smithy shape ``com.amazonaws.kendra#QuerySuggestionsBlockListSummaryItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.query_suggestions_block_list_summary

QuerySuggestionsBlockListSummaryItems: TypeAlias = list[
    "capo_kendra.types.query_suggestions_block_list_summary.QuerySuggestionsBlockListSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QuerySuggestionsBlockListSummaryItems:
    import capo_kendra.types.query_suggestions_block_list_summary

    out: QuerySuggestionsBlockListSummaryItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.query_suggestions_block_list_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
