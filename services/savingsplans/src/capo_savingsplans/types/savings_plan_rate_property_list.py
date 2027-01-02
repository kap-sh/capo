"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanRatePropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_rate_property

SavingsPlanRatePropertyList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_rate_property.SavingsPlanRateProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SavingsPlanRatePropertyList:
    import capo_savingsplans.types.savings_plan_rate_property

    out: SavingsPlanRatePropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_savingsplans.types.savings_plan_rate_property._deserialize_json(item)
        )
    return out
