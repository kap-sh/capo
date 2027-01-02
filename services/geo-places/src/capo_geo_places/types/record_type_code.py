"""Generated from Smithy shape ``com.amazonaws.geoplaces#RecordTypeCode``."""

from typing import Literal, TypeAlias, cast

RecordTypeCode: TypeAlias = Literal[
    "Firm",
    "General",
    "HighRise",
    "PostOfficeBox",
    "Rural",
    "Street",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecordTypeCode:
    return cast(RecordTypeCode, data)
