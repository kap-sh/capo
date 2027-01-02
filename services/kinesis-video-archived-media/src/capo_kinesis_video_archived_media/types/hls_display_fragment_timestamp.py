"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#HLSDisplayFragmentTimestamp``."""

from typing import Literal, TypeAlias

HLSDisplayFragmentTimestamp: TypeAlias = Literal[
    "ALWAYS",
    "NEVER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HLSDisplayFragmentTimestamp) -> str:
    return value
