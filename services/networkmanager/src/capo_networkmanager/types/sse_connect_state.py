"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectState``."""

from typing import Literal, TypeAlias, cast

SseConnectState: TypeAlias = Literal[
    "CREATING",
    "AVAILABLE",
    "UPDATING",
    "FAILED",
    "DELETING",
    "DELETED",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectState) -> str:
    return value


def deserialize_json(data: str) -> SseConnectState:
    return cast(SseConnectState, data)
