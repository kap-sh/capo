"""Generated from Smithy shape ``com.amazonaws.iotdataplane#PayloadFormatIndicator``."""

from typing import Literal, TypeAlias

PayloadFormatIndicator: TypeAlias = Literal[
    "UNSPECIFIED_BYTES",
    "UTF8_DATA",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PayloadFormatIndicator) -> str:
    return value
