"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchDataSourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_source_summary_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class SearchDataSourcesResponse(TypedDict, closed=True):
    data_source_summaries: NotRequired[
        "capo_quicksight.types.data_source_summary_list.DataSourceSummaryList"
    ]
    """<p>A <code>DataSourceSummaries</code> object that returns a summary of a data source.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>A pagination token that can be used in a subsequent request.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchDataSourcesResponse:
    out: SearchDataSourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSourceSummaries") is not None:
        import capo_quicksight.types.data_source_summary_list

        out["data_source_summaries"] = (
            capo_quicksight.types.data_source_summary_list._deserialize_json(
                data["DataSourceSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
