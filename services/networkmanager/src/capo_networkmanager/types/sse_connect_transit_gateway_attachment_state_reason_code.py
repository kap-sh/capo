"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectTransitGatewayAttachmentStateReasonCode``."""

from typing import Literal, TypeAlias, cast

SseConnectTransitGatewayAttachmentStateReasonCode: TypeAlias = Literal[
    "TRANSIT_GATEWAY_OWNER_REJECTED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SseConnectTransitGatewayAttachmentStateReasonCode:
    return cast(SseConnectTransitGatewayAttachmentStateReasonCode, data)
