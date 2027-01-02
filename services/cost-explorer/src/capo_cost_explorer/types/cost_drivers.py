"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostDrivers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_driver

CostDrivers: TypeAlias = list["capo_cost_explorer.types.cost_driver.CostDriver"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostDrivers:
    import capo_cost_explorer.types.cost_driver

    out: CostDrivers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cost_explorer.types.cost_driver._deserialize_aws_json_1_1(item))
    return out
