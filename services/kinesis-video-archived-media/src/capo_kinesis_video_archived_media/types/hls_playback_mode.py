"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#HLSPlaybackMode``."""

from typing import Literal, TypeAlias

HLSPlaybackMode: TypeAlias = Literal[
    "LIVE",
    "LIVE_REPLAY",
    "ON_DEMAND",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HLSPlaybackMode) -> str:
    return value
