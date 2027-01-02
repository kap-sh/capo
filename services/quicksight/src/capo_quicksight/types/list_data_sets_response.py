"""Generated from Smithy shape ``com.amazonaws.quicksight#ListDataSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_set_summary_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListDataSetsResponse(TypedDict, closed=True):
    data_set_summaries: NotRequired[
        "capo_quicksight.types.data_set_summary_list.DataSetSummaryList"
    ]
    """<p>The list of dataset summaries.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSetsResponse:
    out: ListDataSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSetSummaries") is not None:
        import capo_quicksight.types.data_set_summary_list

        out["data_set_summaries"] = (
            capo_quicksight.types.data_set_summary_list._deserialize_json(
                data["DataSetSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
