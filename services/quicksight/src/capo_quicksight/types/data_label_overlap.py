"""Generated from Smithy shape ``com.amazonaws.quicksight#DataLabelOverlap``."""

from typing import Literal, TypeAlias, cast

DataLabelOverlap: TypeAlias = Literal[
    "DISABLE_OVERLAP",
    "ENABLE_OVERLAP",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataLabelOverlap) -> str:
    return value


def _deserialize_json(data: str) -> DataLabelOverlap:
    return cast(DataLabelOverlap, data)
