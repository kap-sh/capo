"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DatasetSourceType``."""

from typing import Literal, TypeAlias, cast

DatasetSourceType: TypeAlias = Literal[
    "KENDRA",
    "SITEWISE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatasetSourceType) -> str:
    return value


def _deserialize_json(data: str) -> DatasetSourceType:
    return cast(DatasetSourceType, data)
