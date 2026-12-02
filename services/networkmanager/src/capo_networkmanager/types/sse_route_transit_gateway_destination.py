"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRouteTransitGatewayDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment_id


class SseRouteTransitGatewayDestination(TypedDict, closed=True):
    sse_connect_transit_gateway_attachment_id: NotRequired[
        "capo_networkmanager.types.sse_connect_transit_gateway_attachment_id.SseConnectTransitGatewayAttachmentId"
    ]
    """<p>The ID of the SSE connect transit gateway attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseRouteTransitGatewayDestination) -> dict:
    out: dict = {}
    if "sse_connect_transit_gateway_attachment_id" in value:
        out["SseConnectTransitGatewayAttachmentId"] = value[
            "sse_connect_transit_gateway_attachment_id"
        ]
    return out


def deserialize_json(data: dict) -> SseRouteTransitGatewayDestination:
    out: SseRouteTransitGatewayDestination = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectTransitGatewayAttachmentId") is not None:
        out["sse_connect_transit_gateway_attachment_id"] = data[
            "SseConnectTransitGatewayAttachmentId"
        ]
    return out
