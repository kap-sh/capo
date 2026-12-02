"""Generated from Smithy shape ``com.amazonaws.budgets#PerBudgetSpendItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.per_budget_spend_item

PerBudgetSpendItemList: TypeAlias = list[
    "capo_budgets.types.per_budget_spend_item.PerBudgetSpendItem"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PerBudgetSpendItemList) -> list:
    import capo_budgets.types.per_budget_spend_item

    out: list = []
    for item in value:
        out.append(
            capo_budgets.types.per_budget_spend_item.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> PerBudgetSpendItemList:
    import capo_budgets.types.per_budget_spend_item

    out: PerBudgetSpendItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_budgets.types.per_budget_spend_item.deserialize_aws_json_1_1(item)
        )
    return out


def redact_sensitive(value: PerBudgetSpendItemList) -> list[Any]:
    import capo_budgets.types.per_budget_spend_item

    return [
        capo_budgets.types.per_budget_spend_item.redact_sensitive(item)
        for item in value
    ]
