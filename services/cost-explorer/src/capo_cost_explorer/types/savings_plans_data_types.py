"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansDataTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.savings_plans_data_type

SavingsPlansDataTypes: TypeAlias = list[
    "capo_cost_explorer.types.savings_plans_data_type.SavingsPlansDataType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SavingsPlansDataTypes) -> list:
    import capo_cost_explorer.types.savings_plans_data_type

    out: list = []
    for item in value:
        out.append(
            capo_cost_explorer.types.savings_plans_data_type._serialize_aws_json_1_1(
                item
            )
        )
    return out
