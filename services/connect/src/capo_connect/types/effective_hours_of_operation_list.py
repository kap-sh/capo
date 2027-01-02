"""Generated from Smithy shape ``com.amazonaws.connect#EffectiveHoursOfOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.effective_hours_of_operations

EffectiveHoursOfOperationList: TypeAlias = list[
    "capo_connect.types.effective_hours_of_operations.EffectiveHoursOfOperations"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EffectiveHoursOfOperationList:
    import capo_connect.types.effective_hours_of_operations

    out: EffectiveHoursOfOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.effective_hours_of_operations._deserialize_json(item)
        )
    return out
