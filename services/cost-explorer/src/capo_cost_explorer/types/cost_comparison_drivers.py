"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostComparisonDrivers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_comparison_driver

CostComparisonDrivers: TypeAlias = list[
    "capo_cost_explorer.types.cost_comparison_driver.CostComparisonDriver"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostComparisonDrivers:
    import capo_cost_explorer.types.cost_comparison_driver

    out: CostComparisonDrivers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_comparison_driver._deserialize_aws_json_1_1(
                item
            )
        )
    return out
