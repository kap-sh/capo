"""Generated from Smithy shape ``com.amazonaws.connect#EffectiveOverrideHoursList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.effective_override_hours

EffectiveOverrideHoursList: TypeAlias = list[
    "capo_connect.types.effective_override_hours.EffectiveOverrideHours"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EffectiveOverrideHoursList:
    import capo_connect.types.effective_override_hours

    out: EffectiveOverrideHoursList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.effective_override_hours._deserialize_json(item))
    return out
