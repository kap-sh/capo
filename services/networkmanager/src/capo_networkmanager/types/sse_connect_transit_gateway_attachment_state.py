"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectTransitGatewayAttachmentState``."""

from typing import Literal, TypeAlias, cast

SseConnectTransitGatewayAttachmentState: TypeAlias = Literal[
    "CREATING",
    "PENDING_ATTACHMENT_ACCEPTANCE",
    "AVAILABLE",
    "UPDATING",
    "FAILED",
    "REJECTED",
    "DELETING",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectTransitGatewayAttachmentState) -> str:
    return value


def deserialize_json(data: str) -> SseConnectTransitGatewayAttachmentState:
    return cast(SseConnectTransitGatewayAttachmentState, data)
