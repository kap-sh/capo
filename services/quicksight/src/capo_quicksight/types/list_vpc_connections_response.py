"""Generated from Smithy shape ``com.amazonaws.quicksight#ListVPCConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.vpc_connection_summary_list


class ListVPCConnectionsResponse(TypedDict, closed=True):
    vpc_connection_summaries: NotRequired[
        "capo_quicksight.types.vpc_connection_summary_list.VPCConnectionSummaryList"
    ]
    """<p>A <code>VPCConnectionSummaries</code> object that returns a summary of VPC connection objects.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVPCConnectionsResponse:
    out: ListVPCConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("VPCConnectionSummaries") is not None:
        import capo_quicksight.types.vpc_connection_summary_list

        out["vpc_connection_summaries"] = (
            capo_quicksight.types.vpc_connection_summary_list._deserialize_json(
                data["VPCConnectionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
