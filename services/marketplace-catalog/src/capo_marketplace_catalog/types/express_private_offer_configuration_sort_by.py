"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ExpressPrivateOfferConfigurationSortBy``."""

from typing import Literal, TypeAlias

ExpressPrivateOfferConfigurationSortBy: TypeAlias = Literal[
    "EntityId",
    "LastModifiedDate",
    "ProductId",
    "State",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExpressPrivateOfferConfigurationSortBy) -> str:
    return value
