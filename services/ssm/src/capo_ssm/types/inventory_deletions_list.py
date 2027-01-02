"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryDeletionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_deletion_status_item

InventoryDeletionsList: TypeAlias = list[
    "capo_ssm.types.inventory_deletion_status_item.InventoryDeletionStatusItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InventoryDeletionsList:
    import capo_ssm.types.inventory_deletion_status_item

    out: InventoryDeletionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.inventory_deletion_status_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
