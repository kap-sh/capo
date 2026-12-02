"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteSource``."""

from typing import Literal, TypeAlias, cast

SseConnectRouteSource: TypeAlias = Literal[
    "SSE",
    "ATTACHED_NETWORK",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteSource) -> str:
    return value


def deserialize_json(data: str) -> SseConnectRouteSource:
    return cast(SseConnectRouteSource, data)
