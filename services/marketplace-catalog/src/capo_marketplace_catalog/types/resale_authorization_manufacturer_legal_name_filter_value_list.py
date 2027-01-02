"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationManufacturerLegalNameFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_string

ResaleAuthorizationManufacturerLegalNameFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.resale_authorization_manufacturer_legal_name_string.ResaleAuthorizationManufacturerLegalNameString"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: ResaleAuthorizationManufacturerLegalNameFilterValueList,
) -> list:
    return list(value)
