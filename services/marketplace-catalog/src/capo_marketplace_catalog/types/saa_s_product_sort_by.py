"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SaaSProductSortBy``."""

from typing import Literal, TypeAlias

SaaSProductSortBy: TypeAlias = Literal[
    "EntityId",
    "ProductTitle",
    "Visibility",
    "LastModifiedDate",
    "DeliveryOptionTypes",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SaaSProductSortBy) -> str:
    return value
