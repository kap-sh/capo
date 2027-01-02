"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan

SavingsPlanList: TypeAlias = list["capo_savingsplans.types.savings_plan.SavingsPlan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanList:
    import capo_savingsplans.types.savings_plan

    out: SavingsPlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_savingsplans.types.savings_plan._deserialize_json(item))
    return out
