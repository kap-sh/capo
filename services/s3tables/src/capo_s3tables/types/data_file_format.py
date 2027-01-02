"""Generated from Smithy shape ``com.amazonaws.s3tables#DataFileFormat``."""

from typing import Literal, TypeAlias

DataFileFormat: TypeAlias = Literal["parquet",]


# --- restJson1 ser/de ---
def _serialize_json(value: DataFileFormat) -> str:
    return value
