"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#HLSFragmentSelectorType``."""

from typing import Literal, TypeAlias

HLSFragmentSelectorType: TypeAlias = Literal[
    "PRODUCER_TIMESTAMP",
    "SERVER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HLSFragmentSelectorType) -> str:
    return value
