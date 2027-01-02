"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansCoverages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.savings_plans_coverage

SavingsPlansCoverages: TypeAlias = list[
    "capo_cost_explorer.types.savings_plans_coverage.SavingsPlansCoverage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SavingsPlansCoverages:
    import capo_cost_explorer.types.savings_plans_coverage

    out: SavingsPlansCoverages = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.savings_plans_coverage._deserialize_aws_json_1_1(
                item
            )
        )
    return out
