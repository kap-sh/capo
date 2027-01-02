"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.filter_value_content

ValueList: TypeAlias = list[
    "capo_marketplace_catalog.types.filter_value_content.FilterValueContent"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ValueList) -> list:
    return list(value)
