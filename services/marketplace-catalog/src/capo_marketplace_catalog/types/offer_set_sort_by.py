"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSetSortBy``."""

from typing import Literal, TypeAlias

OfferSetSortBy: TypeAlias = Literal[
    "Name",
    "State",
    "ReleaseDate",
    "SolutionId",
    "EntityId",
    "LastModifiedDate",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSetSortBy) -> str:
    return value
