"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationEntityIdFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_entity_id_string

ResaleAuthorizationEntityIdFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.resale_authorization_entity_id_string.ResaleAuthorizationEntityIdString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationEntityIdFilterValueList) -> list:
    return list(value)
