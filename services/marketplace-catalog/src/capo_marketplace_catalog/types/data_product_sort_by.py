"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#DataProductSortBy``."""

from typing import Literal, TypeAlias

DataProductSortBy: TypeAlias = Literal[
    "EntityId",
    "ProductTitle",
    "Visibility",
    "LastModifiedDate",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataProductSortBy) -> str:
    return value
