"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AmiProductSortBy``."""

from typing import Literal, TypeAlias

AmiProductSortBy: TypeAlias = Literal[
    "EntityId",
    "LastModifiedDate",
    "ProductTitle",
    "Visibility",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AmiProductSortBy) -> str:
    return value
