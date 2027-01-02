"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationStatusFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_status_string

ResaleAuthorizationStatusFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.resale_authorization_status_string.ResaleAuthorizationStatusString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationStatusFilterValueList) -> list:
    import capo_marketplace_catalog.types.resale_authorization_status_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.resale_authorization_status_string._serialize_json(
                item
            )
        )
    return out
