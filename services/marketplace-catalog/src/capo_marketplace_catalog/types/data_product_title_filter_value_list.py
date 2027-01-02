"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#DataProductTitleFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.data_product_title_string

DataProductTitleFilterValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.data_product_title_string.DataProductTitleString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataProductTitleFilterValueList) -> list:
    return list(value)
