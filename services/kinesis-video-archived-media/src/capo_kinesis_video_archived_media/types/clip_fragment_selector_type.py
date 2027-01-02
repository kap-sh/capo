"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#ClipFragmentSelectorType``."""

from typing import Literal, TypeAlias

ClipFragmentSelectorType: TypeAlias = Literal[
    "PRODUCER_TIMESTAMP",
    "SERVER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ClipFragmentSelectorType) -> str:
    return value
