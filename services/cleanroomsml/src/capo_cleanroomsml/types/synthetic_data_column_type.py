"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#SyntheticDataColumnType``."""

from typing import Literal, TypeAlias, cast

SyntheticDataColumnType: TypeAlias = Literal[
    "CATEGORICAL",
    "NUMERICAL",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> SyntheticDataColumnType:
    return cast(SyntheticDataColumnType, data)
