"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingQualityTier``."""

from typing import Literal, TypeAlias, cast

ListingQualityTier: TypeAlias = Literal[
    "NEEDS_IMPROVEMENT",
    "BASIC",
    "STRONG",
    "EXCELLENT",
]


# --- restJson1 ser/de ---
def serialize_json(value: ListingQualityTier) -> str:
    return value


def deserialize_json(data: str) -> ListingQualityTier:
    return cast(ListingQualityTier, data)
