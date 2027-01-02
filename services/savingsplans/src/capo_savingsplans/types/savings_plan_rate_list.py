"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanRateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_rate

SavingsPlanRateList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_rate.SavingsPlanRate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanRateList:
    import capo_savingsplans.types.savings_plan_rate

    out: SavingsPlanRateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_savingsplans.types.savings_plan_rate._deserialize_json(item))
    return out
