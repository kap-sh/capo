"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#HLSDiscontinuityMode``."""

from typing import Literal, TypeAlias

HLSDiscontinuityMode: TypeAlias = Literal[
    "ALWAYS",
    "NEVER",
    "ON_DISCONTINUITY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HLSDiscontinuityMode) -> str:
    return value
