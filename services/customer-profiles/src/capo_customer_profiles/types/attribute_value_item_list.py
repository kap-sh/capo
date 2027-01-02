"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AttributeValueItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.attribute_value_item

AttributeValueItemList: TypeAlias = list[
    "capo_customer_profiles.types.attribute_value_item.AttributeValueItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AttributeValueItemList:
    import capo_customer_profiles.types.attribute_value_item

    out: AttributeValueItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.attribute_value_item._deserialize_json(item)
        )
    return out
