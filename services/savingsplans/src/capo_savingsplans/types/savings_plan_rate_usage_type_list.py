"""Generated from Smithy shape ``com.amazonaws.savingsplans#SavingsPlanRateUsageTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_savingsplans.types.savings_plan_rate_usage_type

SavingsPlanRateUsageTypeList: TypeAlias = list[
    "capo_savingsplans.types.savings_plan_rate_usage_type.SavingsPlanRateUsageType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SavingsPlanRateUsageTypeList) -> list:
    return list(value)
