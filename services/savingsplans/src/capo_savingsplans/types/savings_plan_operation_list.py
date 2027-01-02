"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_operation

SavingsPlanOperationList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_operation.SavingsPlanOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanOperationList) -> list:
    return list(value)
