"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ProductCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.product_code_list_item

ProductCodeList: TypeAlias = list[
    "capo_imagebuilder.types.product_code_list_item.ProductCodeListItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProductCodeList:
    import capo_imagebuilder.types.product_code_list_item

    out: ProductCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_imagebuilder.types.product_code_list_item._deserialize_json(item)
        )
    return out
