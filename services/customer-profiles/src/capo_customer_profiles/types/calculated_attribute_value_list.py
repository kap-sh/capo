"""Generated from Smithy shape ``com.amazonaws.customerprofiles#CalculatedAttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.calculated_attribute_value

CalculatedAttributeValueList: TypeAlias = list[
    "capo_customer_profiles.types.calculated_attribute_value.CalculatedAttributeValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CalculatedAttributeValueList:
    import capo_customer_profiles.types.calculated_attribute_value

    out: CalculatedAttributeValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.calculated_attribute_value._deserialize_json(
                item
            )
        )
    return out
