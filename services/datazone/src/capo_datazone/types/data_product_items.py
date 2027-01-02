"""Generated from Smithy shape ``com.amazonaws.datazone#DataProductItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.data_product_item

DataProductItems: TypeAlias = list[
    "capo_datazone.types.data_product_item.DataProductItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataProductItems) -> list:
    import capo_datazone.types.data_product_item

    out: list = []
    for item in value:
        out.append(capo_datazone.types.data_product_item._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DataProductItems:
    import capo_datazone.types.data_product_item

    out: DataProductItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.data_product_item._deserialize_json(item))
    return out
