"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_type

SavingsPlanTypeList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_type.SavingsPlanType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanTypeList) -> list:
    import capo_savingsplans.types.savings_plan_type

    out: list = []
    for item in value:
        out.append(capo_savingsplans.types.savings_plan_type._serialize_json(item))
    return out
