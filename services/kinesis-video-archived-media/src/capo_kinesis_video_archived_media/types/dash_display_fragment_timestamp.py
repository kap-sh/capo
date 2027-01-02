"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#DASHDisplayFragmentTimestamp``."""

from typing import Literal, TypeAlias

DASHDisplayFragmentTimestamp: TypeAlias = Literal[
    "ALWAYS",
    "NEVER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DASHDisplayFragmentTimestamp) -> str:
    return value
