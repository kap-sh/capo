"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetLimitDimensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.budget_limit_dimension

BudgetLimitDimensions: TypeAlias = list[
    "capo_budgets.types.budget_limit_dimension.BudgetLimitDimension"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BudgetLimitDimensions) -> list:
    import capo_budgets.types.budget_limit_dimension

    out: list = []
    for item in value:
        out.append(
            capo_budgets.types.budget_limit_dimension.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> BudgetLimitDimensions:
    import capo_budgets.types.budget_limit_dimension

    out: BudgetLimitDimensions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_budgets.types.budget_limit_dimension.deserialize_aws_json_1_1(item)
        )
    return out
