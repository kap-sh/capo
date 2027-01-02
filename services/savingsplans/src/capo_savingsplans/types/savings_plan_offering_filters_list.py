"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanOfferingFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_offering_filter_element

SavingsPlanOfferingFiltersList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_offering_filter_element.SavingsPlanOfferingFilterElement"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanOfferingFiltersList) -> list:
    import capo_savingsplans.types.savings_plan_offering_filter_element

    out: list = []
    for item in value:
        out.append(
            capo_savingsplans.types.savings_plan_offering_filter_element._serialize_json(
                item
            )
        )
    return out
