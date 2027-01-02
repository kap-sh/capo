"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_filter_list
    import capo_ssm.types.inventory_group_name


class InventoryGroup(TypedDict, closed=True):
    name: "capo_ssm.types.inventory_group_name.InventoryGroupName"
    """<p>The name of the group.</p>"""
    filters: "capo_ssm.types.inventory_filter_list.InventoryFilterList"
    """<p>Filters define the criteria for the group. The <code>matchingCount</code> field displays the number of resources that match the criteria. The <code>notMatchingCount</code> field displays the number of resources that don't match the criteria. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryGroup) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_ssm.types.inventory_filter_list

    out["Filters"] = capo_ssm.types.inventory_filter_list._serialize_aws_json_1_1(
        value["filters"]
    )
    return out
