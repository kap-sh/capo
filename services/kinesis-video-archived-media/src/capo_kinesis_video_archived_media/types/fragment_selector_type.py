"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#FragmentSelectorType``."""

from typing import Literal, TypeAlias

FragmentSelectorType: TypeAlias = Literal[
    "PRODUCER_TIMESTAMP",
    "SERVER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FragmentSelectorType) -> str:
    return value
