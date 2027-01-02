"""Generated from Smithy shape ``com.amazonaws.connect#RecordType``."""

from typing import Literal, TypeAlias, cast

RecordType: TypeAlias = Literal[
    "INITIATION",
    "EXECUTION_START",
    "OBSERVATION",
    "COMPLETION",
    "MESSAGE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RecordType:
    return cast(RecordType, data)
