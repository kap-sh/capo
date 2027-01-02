"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostAndUsageComparisons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_and_usage_comparison

CostAndUsageComparisons: TypeAlias = list[
    "capo_cost_explorer.types.cost_and_usage_comparison.CostAndUsageComparison"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CostAndUsageComparisons:
    import capo_cost_explorer.types.cost_and_usage_comparison

    out: CostAndUsageComparisons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.cost_and_usage_comparison._deserialize_aws_json_1_1(
                item
            )
        )
    return out
