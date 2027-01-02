"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationOfferExtendedStatusFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_offer_extended_status_string

ResaleAuthorizationOfferExtendedStatusFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.resale_authorization_offer_extended_status_string.ResaleAuthorizationOfferExtendedStatusString"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: ResaleAuthorizationOfferExtendedStatusFilterValueList,
) -> list:
    return list(value)
