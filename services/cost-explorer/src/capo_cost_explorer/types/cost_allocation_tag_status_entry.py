"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostAllocationTagStatusEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_status
    import capo_cost_explorer.types.tag_key


class CostAllocationTagStatusEntry(TypedDict, closed=True):
    tag_key: "capo_cost_explorer.types.tag_key.TagKey"
    """<p>The key identifies the cost allocation tag. Use the key exactly as <code>ListCostAllocationTags</code> returns it. Tag keys are case sensitive, and some tag types have a prefix in the key.</p>"""
    status: (
        "capo_cost_explorer.types.cost_allocation_tag_status.CostAllocationTagStatus"
    )
    """<p>The status of a cost allocation tag. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CostAllocationTagStatusEntry) -> dict:
    out: dict = {}
    out["TagKey"] = value["tag_key"]
    import capo_cost_explorer.types.cost_allocation_tag_status

    out["Status"] = (
        capo_cost_explorer.types.cost_allocation_tag_status._serialize_aws_json_1_1(
            value["status"]
        )
    )
    return out
