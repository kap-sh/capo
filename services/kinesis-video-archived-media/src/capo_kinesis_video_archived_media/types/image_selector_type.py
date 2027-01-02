"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#ImageSelectorType``."""

from typing import Literal, TypeAlias

ImageSelectorType: TypeAlias = Literal[
    "PRODUCER_TIMESTAMP",
    "SERVER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ImageSelectorType) -> str:
    return value
