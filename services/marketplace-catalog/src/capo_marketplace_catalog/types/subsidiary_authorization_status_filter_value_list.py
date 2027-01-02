"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#SubsidiaryAuthorizationStatusFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.subsidiary_authorization_status_string

SubsidiaryAuthorizationStatusFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.subsidiary_authorization_status_string.SubsidiaryAuthorizationStatusString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubsidiaryAuthorizationStatusFilterValueList) -> list:
    import capo_marketplace_catalog.types.subsidiary_authorization_status_string

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_catalog.types.subsidiary_authorization_status_string._serialize_json(
                item
            )
        )
    return out
