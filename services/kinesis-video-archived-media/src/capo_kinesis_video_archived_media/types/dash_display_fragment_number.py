"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#DASHDisplayFragmentNumber``."""

from typing import Literal, TypeAlias

DASHDisplayFragmentNumber: TypeAlias = Literal[
    "ALWAYS",
    "NEVER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DASHDisplayFragmentNumber) -> str:
    return value
