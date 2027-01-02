"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchTopicsV2Request``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.max_results
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_search_filter_list


class SearchTopicsV2Request(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the topic that you want to search.</p>"""
    filters: "capo_quicksight.types.topic_search_filter_list.TopicSearchFilterList"
    """<p>The filters that you want to use to search for the topic.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    max_results: NotRequired["capo_quicksight.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned per request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTopicsV2Request) -> dict:
    out: dict = {}
    import capo_quicksight.types.topic_search_filter_list

    out["Filters"] = capo_quicksight.types.topic_search_filter_list._serialize_json(
        value["filters"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def _redact_sensitive(value: SearchTopicsV2Request) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filters" in value:
        import capo_quicksight.types.topic_search_filter_list

        out["filters"] = (
            capo_quicksight.types.topic_search_filter_list._redact_sensitive(
                value["filters"]
            )
        )
    return out
