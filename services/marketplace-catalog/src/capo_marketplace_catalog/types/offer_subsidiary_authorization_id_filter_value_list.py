"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#OfferSubsidiaryAuthorizationIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.offer_subsidiary_authorization_id_string

OfferSubsidiaryAuthorizationIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.offer_subsidiary_authorization_id_string.OfferSubsidiaryAuthorizationIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OfferSubsidiaryAuthorizationIdFilterValueList) -> list:
    return list(value)
