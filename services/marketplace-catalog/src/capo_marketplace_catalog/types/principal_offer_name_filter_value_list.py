"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferNameFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_name_string

PrincipalOfferNameFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.principal_offer_name_string.PrincipalOfferNameString"
]


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferNameFilterValueList) -> list:
    return list(value)


def deserialize_json(data: list) -> PrincipalOfferNameFilterValueList:
    return [item for item in data if item is not None]
