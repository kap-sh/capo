"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansUtilizationDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.savings_plans_utilization_detail

SavingsPlansUtilizationDetails: TypeAlias = list[
    "capo_cost_explorer.types.savings_plans_utilization_detail.SavingsPlansUtilizationDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SavingsPlansUtilizationDetails:
    import capo_cost_explorer.types.savings_plans_utilization_detail

    out: SavingsPlansUtilizationDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.savings_plans_utilization_detail._deserialize_aws_json_1_1(
                item
            )
        )
    return out
