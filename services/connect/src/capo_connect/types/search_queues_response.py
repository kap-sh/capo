"""Generated from Smithy shape ``com.amazonaws.connect#SearchQueuesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token2500
    import capo_connect.types.queue_search_summary_list


class SearchQueuesResponse(TypedDict, closed=True):
    queues: NotRequired[
        "capo_connect.types.queue_search_summary_list.QueueSearchSummaryList"
    ]
    """<p>Information about the queues.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The total number of queues which matched your search query.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchQueuesResponse:
    out: SearchQueuesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Queues") is not None:
        import capo_connect.types.queue_search_summary_list

        out["queues"] = capo_connect.types.queue_search_summary_list._deserialize_json(
            data["Queues"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
