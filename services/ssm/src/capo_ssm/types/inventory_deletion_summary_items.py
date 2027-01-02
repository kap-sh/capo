"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryDeletionSummaryItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_deletion_summary_item

InventoryDeletionSummaryItems: TypeAlias = list[
    "capo_ssm.types.inventory_deletion_summary_item.InventoryDeletionSummaryItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InventoryDeletionSummaryItems:
    import capo_ssm.types.inventory_deletion_summary_item

    out: InventoryDeletionSummaryItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.inventory_deletion_summary_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
