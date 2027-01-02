"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.plan

PlanList: TypeAlias = list["capo_appmonetization.types.plan.Plan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PlanList:
    import capo_appmonetization.types.plan

    out: PlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.plan._deserialize_json(item))
    return out
