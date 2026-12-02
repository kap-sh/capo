"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectPeerHealthStatus``."""

from typing import Literal, TypeAlias, cast

SseConnectPeerHealthStatus: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectPeerHealthStatus) -> str:
    return value


def deserialize_json(data: str) -> SseConnectPeerHealthStatus:
    return cast(SseConnectPeerHealthStatus, data)
