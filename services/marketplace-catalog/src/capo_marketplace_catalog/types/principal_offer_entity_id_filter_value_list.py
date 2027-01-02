"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferEntityIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_entity_id_string

PrincipalOfferEntityIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_entity_id_string.PrincipalOfferEntityIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PrincipalOfferEntityIdFilterValueList) -> list:
    return list(value)
