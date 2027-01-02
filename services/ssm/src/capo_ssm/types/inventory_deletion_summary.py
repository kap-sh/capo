"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryDeletionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_deletion_summary_items
    import capo_ssm.types.remaining_count
    import capo_ssm.types.total_count


class InventoryDeletionSummary(TypedDict, closed=True):
    total_count: "capo_ssm.types.total_count.TotalCount"
    """<p>The total number of items to delete. This count doesn't change during the delete operation.</p>"""
    remaining_count: "capo_ssm.types.remaining_count.RemainingCount"
    """<p>Remaining number of items to delete.</p>"""
    summary_items: NotRequired[
        "capo_ssm.types.inventory_deletion_summary_items.InventoryDeletionSummaryItems"
    ]
    """<p>A list of counts and versions for deleted items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InventoryDeletionSummary:
    out: InventoryDeletionSummary = {}  # type: ignore[typeddict-item]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    else:
        out["total_count"] = 0
    if data.get("RemainingCount") is not None:
        out["remaining_count"] = data["RemainingCount"]
    else:
        out["remaining_count"] = 0
    if data.get("SummaryItems") is not None:
        import capo_ssm.types.inventory_deletion_summary_items

        out["summary_items"] = (
            capo_ssm.types.inventory_deletion_summary_items._deserialize_aws_json_1_1(
                data["SummaryItems"]
            )
        )
    return out
