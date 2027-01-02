"""Generated from Smithy shape ``com.amazonaws.budgets#Budgets``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_budgets.types.budget

Budgets: TypeAlias = list["capo_budgets.types.budget.Budget"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Budgets:
    import capo_budgets.types.budget

    out: Budgets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_budgets.types.budget._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: Budgets) -> list[Any]:
    import capo_budgets.types.budget

    return [capo_budgets.types.budget._redact_sensitive(item) for item in value]
