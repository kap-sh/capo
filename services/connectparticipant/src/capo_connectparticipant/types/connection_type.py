"""Generated from Smithy shape ``com.amazonaws.connectparticipant#ConnectionType``."""

from typing import Literal, TypeAlias

ConnectionType: TypeAlias = Literal[
    "WEBSOCKET",
    "CONNECTION_CREDENTIALS",
    "WEBRTC_CONNECTION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectionType) -> str:
    return value
