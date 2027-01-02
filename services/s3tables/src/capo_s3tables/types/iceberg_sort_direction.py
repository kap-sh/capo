"""Generated from Smithy shape ``com.amazonaws.s3tables#IcebergSortDirection``."""

from typing import Literal, TypeAlias

IcebergSortDirection: TypeAlias = Literal[
    "asc",
    "desc",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IcebergSortDirection) -> str:
    return value
