"""Generated from Smithy shape ``com.amazonaws.s3tables#IcebergNullOrder``."""

from typing import Literal, TypeAlias

IcebergNullOrder: TypeAlias = Literal[
    "nulls-first",
    "nulls-last",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IcebergNullOrder) -> str:
    return value
