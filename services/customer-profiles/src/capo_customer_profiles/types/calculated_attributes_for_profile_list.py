"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CalculatedAttributesForProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.list_calculated_attribute_for_profile_item

CalculatedAttributesForProfileList: TypeAlias = list[
    "capo_customer_profiles.types.list_calculated_attribute_for_profile_item.ListCalculatedAttributeForProfileItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> CalculatedAttributesForProfileList:
    import capo_customer_profiles.types.list_calculated_attribute_for_profile_item

    out: CalculatedAttributesForProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.list_calculated_attribute_for_profile_item.deserialize_json(
                item
            )
        )
    return out
