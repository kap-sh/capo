"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContainerProductSortBy``."""

from typing import Literal, TypeAlias

ContainerProductSortBy: TypeAlias = Literal[
    "EntityId",
    "LastModifiedDate",
    "ProductTitle",
    "Visibility",
    "CompatibleAWSServices",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerProductSortBy) -> str:
    return value
