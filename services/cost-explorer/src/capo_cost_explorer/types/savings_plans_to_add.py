"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansToAdd``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.savings_plans

SavingsPlansToAdd: TypeAlias = list[
    "capo_cost_explorer.types.savings_plans.SavingsPlans"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SavingsPlansToAdd) -> list:
    import capo_cost_explorer.types.savings_plans

    out: list = []
    for item in value:
        out.append(capo_cost_explorer.types.savings_plans._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> SavingsPlansToAdd:
    import capo_cost_explorer.types.savings_plans

    out: SavingsPlansToAdd = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.savings_plans._deserialize_aws_json_1_1(item)
        )
    return out
