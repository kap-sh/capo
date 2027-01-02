"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DatasetSourceFormat``."""

from typing import Literal, TypeAlias, cast

DatasetSourceFormat: TypeAlias = Literal[
    "KNOWLEDGE_BASE",
    "TIMESERIES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatasetSourceFormat) -> str:
    return value


def _deserialize_json(data: str) -> DatasetSourceFormat:
    return cast(DatasetSourceFormat, data)
