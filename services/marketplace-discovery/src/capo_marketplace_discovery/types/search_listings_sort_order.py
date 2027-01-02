"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchListingsSortOrder``."""

from typing import Literal, TypeAlias

SearchListingsSortOrder: TypeAlias = Literal[
    "DESCENDING",
    "ASCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchListingsSortOrder) -> str:
    return value
