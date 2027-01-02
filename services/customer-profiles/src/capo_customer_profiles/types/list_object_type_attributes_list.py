"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListObjectTypeAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_object_type_attribute_item

ListObjectTypeAttributesList: TypeAlias = list[
    "capo_customer_profiles.types.list_object_type_attribute_item.ListObjectTypeAttributeItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListObjectTypeAttributesList:
    import capo_customer_profiles.types.list_object_type_attribute_item

    out: ListObjectTypeAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_object_type_attribute_item._deserialize_json(
                item
            )
        )
    return out
