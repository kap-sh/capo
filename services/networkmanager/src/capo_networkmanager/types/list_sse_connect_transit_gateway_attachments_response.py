"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListSseConnectTransitGatewayAttachmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_list


class ListSseConnectTransitGatewayAttachmentsResponse(TypedDict, closed=True):
    sse_connect_transit_gateway_attachments: "capo_networkmanager.types.sse_connect_transit_gateway_attachment_list.SseConnectTransitGatewayAttachmentList"
    """<p>The SSE connect transit gateway attachments.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSseConnectTransitGatewayAttachmentsResponse:
    out: ListSseConnectTransitGatewayAttachmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachments") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment_list

        out["sse_connect_transit_gateway_attachments"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment_list._deserialize_json(
                data["SseConnectTransitGatewayAttachments"]
            )
        )
    else:
        out["sse_connect_transit_gateway_attachments"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
