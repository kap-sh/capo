"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryDeletionSummaryItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_item_schema_version
    import capo_ssm.types.remaining_count
    import capo_ssm.types.resource_count


class InventoryDeletionSummaryItem(TypedDict, closed=True):
    version: NotRequired[
        "capo_ssm.types.inventory_item_schema_version.InventoryItemSchemaVersion"
    ]
    """<p>The inventory type version.</p>"""
    count: "capo_ssm.types.resource_count.ResourceCount"
    """<p>A count of the number of deleted items.</p>"""
    remaining_count: "capo_ssm.types.remaining_count.RemainingCount"
    """<p>The remaining number of items to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InventoryDeletionSummaryItem:
    out: InventoryDeletionSummaryItem = {}  # type: ignore[typeddict-item]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("RemainingCount") is not None:
        out["remaining_count"] = data["RemainingCount"]
    else:
        out["remaining_count"] = 0
    return out
