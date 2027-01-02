"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#DASHPlaybackMode``."""

from typing import Literal, TypeAlias

DASHPlaybackMode: TypeAlias = Literal[
    "LIVE",
    "LIVE_REPLAY",
    "ON_DEMAND",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DASHPlaybackMode) -> str:
    return value
