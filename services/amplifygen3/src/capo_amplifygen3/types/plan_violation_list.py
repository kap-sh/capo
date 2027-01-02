"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PlanViolationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.plan_violation

PlanViolationList: TypeAlias = list[
    "capo_amplifygen3.types.plan_violation.PlanViolation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PlanViolationList:
    import capo_amplifygen3.types.plan_violation

    out: PlanViolationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.plan_violation._deserialize_json(item))
    return out
