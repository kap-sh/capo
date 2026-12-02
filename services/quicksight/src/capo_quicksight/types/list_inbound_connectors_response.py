"""Generated from Smithy shape ``com.amazonaws.quicksight#ListInboundConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector_summary_list
    import capo_quicksight.types.status_code2


class ListInboundConnectorsResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    inbound_connector_summaries: "capo_quicksight.types.inbound_connector_summary_list.InboundConnectorSummaryList"
    """<p>A list of inbound connector summaries.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListInboundConnectorsResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_quicksight.types.inbound_connector_summary_list

    out["InboundConnectorSummaries"] = (
        capo_quicksight.types.inbound_connector_summary_list.serialize_json(
            value["inbound_connector_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListInboundConnectorsResponse:
    out: ListInboundConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("InboundConnectorSummaries") is not None:
        import capo_quicksight.types.inbound_connector_summary_list

        out["inbound_connector_summaries"] = (
            capo_quicksight.types.inbound_connector_summary_list.deserialize_json(
                data["InboundConnectorSummaries"]
            )
        )
    else:
        out["inbound_connector_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
