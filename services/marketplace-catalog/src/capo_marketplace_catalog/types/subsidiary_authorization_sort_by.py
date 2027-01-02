"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SubsidiaryAuthorizationSortBy``."""

from typing import Literal, TypeAlias

SubsidiaryAuthorizationSortBy: TypeAlias = Literal[
    "EntityId",
    "Status",
    "ResourceId",
    "SubsidiaryAccountId",
    "CreatedDate",
    "LastModifiedDate",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubsidiaryAuthorizationSortBy) -> str:
    return value
