"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateSseConnectTransitGatewayAttachmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment


class CreateSseConnectTransitGatewayAttachmentResponse(TypedDict, closed=True):
    sse_connect_transit_gateway_attachment: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment.SseConnectTransitGatewayAttachment"
    ]
    """<p>Information about the SSE connect transit gateway attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSseConnectTransitGatewayAttachmentResponse) -> dict:
    out: dict = {}
    if "sse_connect_transit_gateway_attachment" in value:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment

        out["SseConnectTransitGatewayAttachment"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment.serialize_json(
                value["sse_connect_transit_gateway_attachment"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateSseConnectTransitGatewayAttachmentResponse:
    out: CreateSseConnectTransitGatewayAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachment") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment

        out["sse_connect_transit_gateway_attachment"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment.deserialize_json(
                data["SseConnectTransitGatewayAttachment"]
            )
        )
    return out
