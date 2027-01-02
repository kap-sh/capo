"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryItemEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_item_entry

InventoryItemEntryList: TypeAlias = list[
    "capo_ssm.types.inventory_item_entry.InventoryItemEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryItemEntryList) -> list:
    import capo_ssm.types.inventory_item_entry

    out: list = []
    for item in value:
        out.append(capo_ssm.types.inventory_item_entry._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InventoryItemEntryList:
    import capo_ssm.types.inventory_item_entry

    out: InventoryItemEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.inventory_item_entry._deserialize_aws_json_1_1(item))
    return out
