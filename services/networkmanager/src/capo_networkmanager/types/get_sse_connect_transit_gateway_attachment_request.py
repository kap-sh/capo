"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetSseConnectTransitGatewayAttachmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_id


class GetSseConnectTransitGatewayAttachmentRequest(TypedDict, closed=True):
    sse_connect_transit_gateway_attachment_id: "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId"
    """<p>The ID of the SSE connect transit gateway attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSseConnectTransitGatewayAttachmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSseConnectTransitGatewayAttachmentRequest:
    out: GetSseConnectTransitGatewayAttachmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachmentId") is not None:
        out["sse_connect_transit_gateway_attachment_id"] = data[
            "SseConnectTransitGatewayAttachmentId"
        ]
    else:
        out["sse_connect_transit_gateway_attachment_id"] = ""
    return out
