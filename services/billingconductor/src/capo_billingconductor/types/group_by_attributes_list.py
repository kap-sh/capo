"""Generated from Smithy shape ``com.amazonaws.billingconductor#GroupByAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.group_by_attribute_name

GroupByAttributesList: TypeAlias = list[
    "capo_billingconductor.types.group_by_attribute_name.GroupByAttributeName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GroupByAttributesList) -> list:
    import capo_billingconductor.types.group_by_attribute_name

    out: list = []
    for item in value:
        out.append(
            capo_billingconductor.types.group_by_attribute_name._serialize_json(item)
        )
    return out
