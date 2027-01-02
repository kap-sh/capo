"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingRatePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_offering_rate_property

SavingsPlanOfferingRatePropertyList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_offering_rate_property.SavingsPlanOfferingRateProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanOfferingRatePropertyList:
    import capo_savingsplans.types.savings_plan_offering_rate_property

    out: SavingsPlanOfferingRatePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_savingsplans.types.savings_plan_offering_rate_property._deserialize_json(
                item
            )
        )
    return out
