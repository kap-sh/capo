"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectTransitGatewayAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment

SseConnectTransitGatewayAttachmentList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_transit_gateway_attachment.SseConnectTransitGatewayAttachment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SseConnectTransitGatewayAttachmentList:
    import capo_networkmanager.types.sse_connect_transit_gateway_attachment

    out: SseConnectTransitGatewayAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.sse_connect_transit_gateway_attachment._deserialize_json(
                item
            )
        )
    return out
