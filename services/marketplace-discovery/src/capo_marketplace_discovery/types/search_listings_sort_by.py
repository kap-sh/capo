"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchListingsSortBy``."""

from typing import Literal, TypeAlias

SearchListingsSortBy: TypeAlias = Literal[
    "RELEVANCE",
    "AVERAGE_CUSTOMER_RATING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchListingsSortBy) -> str:
    return value
