"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_filter

SavingsPlanFilterList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_filter.SavingsPlanFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanFilterList) -> list:
    import capo_savingsplans.types.savings_plan_filter

    out: list = []
    for item in value:
        out.append(capo_savingsplans.types.savings_plan_filter._serialize_json(item))
    return out
