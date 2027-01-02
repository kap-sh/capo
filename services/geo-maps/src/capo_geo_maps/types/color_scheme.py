"""Generated from Smithy shape ``com.amazonaws.geomaps#ColorScheme``."""

from typing import Literal, TypeAlias

ColorScheme: TypeAlias = Literal[
    "Light",
    "Dark",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColorScheme) -> str:
    return value
