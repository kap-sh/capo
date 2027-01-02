"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_state

SavingsPlanStateList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_state.SavingsPlanState"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanStateList) -> list:
    import capo_savingsplans.types.savings_plan_state

    out: list = []
    for item in value:
        out.append(capo_savingsplans.types.savings_plan_state._serialize_json(item))
    return out
