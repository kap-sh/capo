"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#FieldTextList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.field_text_item

FieldTextList: TypeAlias = list[
    "capo_marketplace_catalog.types.field_text_item.FieldTextItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FieldTextList:
    return [item for item in data if item is not None]
