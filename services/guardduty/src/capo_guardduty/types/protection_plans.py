"""Generated from Smithy shape ``com.amazonaws.guardduty#ProtectionPlans``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.protection_plan

ProtectionPlans: TypeAlias = list["capo_guardduty.types.protection_plan.ProtectionPlan"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProtectionPlans:
    import capo_guardduty.types.protection_plan

    out: ProtectionPlans = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.protection_plan._deserialize_json(item))
    return out
