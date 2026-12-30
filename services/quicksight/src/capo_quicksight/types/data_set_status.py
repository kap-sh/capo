"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSetStatus``."""

from typing import Literal, TypeAlias, cast

DataSetStatus: TypeAlias = Literal[
    "CREATING",
    "UPDATING",
    "ACTIVE",
    "FAILED",
    "DELETING",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> DataSetStatus:
    return cast(DataSetStatus, data)
