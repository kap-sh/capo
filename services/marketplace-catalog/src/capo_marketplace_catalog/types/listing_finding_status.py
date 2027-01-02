"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ListingFindingStatus``."""

from typing import Literal, TypeAlias, cast

ListingFindingStatus: TypeAlias = Literal[
    "PASS",
    "FAIL",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ListingFindingStatus:
    return cast(ListingFindingStatus, data)
