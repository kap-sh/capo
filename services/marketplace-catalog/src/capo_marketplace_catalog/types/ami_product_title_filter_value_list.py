"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AmiProductTitleFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.ami_product_title_string

AmiProductTitleFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.ami_product_title_string.AmiProductTitleString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AmiProductTitleFilterValueList) -> list:
    return list(value)
