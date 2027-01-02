"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchTopicsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.topic_v2_summaries


class SearchTopicsV2Response(TypedDict, closed=True):
    topic_summary_list: NotRequired[
        "capo_quicksight.types.topic_v2_summaries.TopicV2Summaries"
    ]
    """<p>A list of topic summaries that is returned by the search topic request.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchTopicsV2Response:
    out: SearchTopicsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("TopicSummaryList") is not None:
        import capo_quicksight.types.topic_v2_summaries

        out["topic_summary_list"] = (
            capo_quicksight.types.topic_v2_summaries._deserialize_json(
                data["TopicSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
