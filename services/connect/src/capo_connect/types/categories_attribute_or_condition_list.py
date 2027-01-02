"""Generated from Smithy shape ``com.amazonaws.connect#CategoriesAttributeOrConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.categories_attribute_and_condition

CategoriesAttributeOrConditionList: TypeAlias = list[
    "capo_connect.types.categories_attribute_and_condition.CategoriesAttributeAndCondition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoriesAttributeOrConditionList) -> list:
    import capo_connect.types.categories_attribute_and_condition

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.categories_attribute_and_condition._serialize_json(item)
        )
    return out
