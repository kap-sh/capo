"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#DASHFragmentSelectorType``."""

from typing import Literal, TypeAlias

DASHFragmentSelectorType: TypeAlias = Literal[
    "PRODUCER_TIMESTAMP",
    "SERVER_TIMESTAMP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DASHFragmentSelectorType) -> str:
    return value
