"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteSource``."""

from typing import Literal, TypeAlias, cast

SseConnectRouteSource: TypeAlias = Literal[
    "SSE",
    "ATTACHED_NETWORK",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SseConnectRouteSource:
    return cast(SseConnectRouteSource, data)
