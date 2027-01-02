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
def _deserialize_json(data: dict) -> CreateSseConnectTransitGatewayAttachmentResponse:
    out: CreateSseConnectTransitGatewayAttachmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachment") is not None:
        import capo_networkmanager.types.sse_connect_transit_gateway_attachment

        out["sse_connect_transit_gateway_attachment"] = (
            capo_networkmanager.types.sse_connect_transit_gateway_attachment._deserialize_json(
                data["SseConnectTransitGatewayAttachment"]
            )
        )
    return out
