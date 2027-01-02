"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_offering

SavingsPlanOfferingsList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_offering.SavingsPlanOffering"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanOfferingsList:
    import capo_savingsplans.types.savings_plan_offering

    out: SavingsPlanOfferingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_savingsplans.types.savings_plan_offering._deserialize_json(item)
        )
    return out
