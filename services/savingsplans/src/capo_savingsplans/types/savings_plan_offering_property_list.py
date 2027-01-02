"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_offering_property

SavingsPlanOfferingPropertyList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_offering_property.SavingsPlanOfferingProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanOfferingPropertyList:
    import capo_savingsplans.types.savings_plan_offering_property

    out: SavingsPlanOfferingPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_savingsplans.types.savings_plan_offering_property._deserialize_json(
                item
            )
        )
    return out
