"""Generated from Smithy shape ``com.amazonaws.iot#EffectivePolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.effective_policy

EffectivePolicies: TypeAlias = list["capo_iot.types.effective_policy.EffectivePolicy"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EffectivePolicies:
    import capo_iot.types.effective_policy

    out: EffectivePolicies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.effective_policy._deserialize_json(item))
    return out
