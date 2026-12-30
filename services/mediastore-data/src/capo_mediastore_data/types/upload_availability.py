"""Generated from Smithy shape ``com.amazonaws.mediastoredata#UploadAvailability``."""

from typing import Literal, TypeAlias

UploadAvailability: TypeAlias = Literal[
    "STANDARD",
    "STREAMING",
]


# --- restJson1 ser/de ---
def serialize_json(value: UploadAvailability) -> str:
    return value
