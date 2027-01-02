"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryItemAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_item_attribute

InventoryItemAttributeList: TypeAlias = list[
    "capo_ssm.types.inventory_item_attribute.InventoryItemAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InventoryItemAttributeList:
    import capo_ssm.types.inventory_item_attribute

    out: InventoryItemAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.inventory_item_attribute._deserialize_aws_json_1_1(item)
        )
    return out
