"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetedAndActualAmountsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.budgeted_and_actual_amounts

BudgetedAndActualAmountsList: TypeAlias = list[
    "capo_budgets.types.budgeted_and_actual_amounts.BudgetedAndActualAmounts"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BudgetedAndActualAmountsList:
    import capo_budgets.types.budgeted_and_actual_amounts

    out: BudgetedAndActualAmountsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_budgets.types.budgeted_and_actual_amounts._deserialize_aws_json_1_1(
                item
            )
        )
    return out
