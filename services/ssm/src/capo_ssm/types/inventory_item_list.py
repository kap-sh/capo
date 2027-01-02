"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_item

InventoryItemList: TypeAlias = list["capo_ssm.types.inventory_item.InventoryItem"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryItemList) -> list:
    import capo_ssm.types.inventory_item

    out: list = []
    for item in value:
        out.append(capo_ssm.types.inventory_item._serialize_aws_json_1_1(item))
    return out
