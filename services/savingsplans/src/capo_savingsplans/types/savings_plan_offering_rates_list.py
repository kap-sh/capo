"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingRatesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_offering_rate

SavingsPlanOfferingRatesList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_offering_rate.SavingsPlanOfferingRate"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanOfferingRatesList:
    import capo_savingsplans.types.savings_plan_offering_rate

    out: SavingsPlanOfferingRatesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_savingsplans.types.savings_plan_offering_rate._deserialize_json(item)
        )
    return out
