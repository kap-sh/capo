"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SubsidiaryAuthorizationStatusString``."""

from typing import Literal, TypeAlias

SubsidiaryAuthorizationStatusString: TypeAlias = Literal[
    "Draft",
    "Active",
    "Restricted",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubsidiaryAuthorizationStatusString) -> str:
    return value
