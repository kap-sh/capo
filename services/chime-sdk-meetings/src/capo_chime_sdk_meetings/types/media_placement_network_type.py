"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#MediaPlacementNetworkType``."""

from typing import Literal, TypeAlias

MediaPlacementNetworkType: TypeAlias = Literal[
    "Ipv4Only",
    "DualStack",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MediaPlacementNetworkType) -> str:
    return value
