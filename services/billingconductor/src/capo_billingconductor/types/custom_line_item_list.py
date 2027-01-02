"""Generated from Smithy shape ``com.amazonaws.billingconductor#CustomLineItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.custom_line_item_list_element

CustomLineItemList: TypeAlias = list[
    "capo_billingconductor.types.custom_line_item_list_element.CustomLineItemListElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomLineItemList:
    import capo_billingconductor.types.custom_line_item_list_element

    out: CustomLineItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.custom_line_item_list_element._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: CustomLineItemList) -> list[Any]:
    import capo_billingconductor.types.custom_line_item_list_element

    return [
        capo_billingconductor.types.custom_line_item_list_element._redact_sensitive(
            item
        )
        for item in value
    ]
