"""Generated from Smithy shape ``com.amazonaws.geomaps#LabelSize``."""

from typing import Literal, TypeAlias

LabelSize: TypeAlias = Literal[
    "Small",
    "Large",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LabelSize) -> str:
    return value
