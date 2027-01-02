"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_override

HoursOfOperationOverrideList: TypeAlias = list[
    "capo_connect.types.hours_of_operation_override.HoursOfOperationOverride"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HoursOfOperationOverrideList:
    import capo_connect.types.hours_of_operation_override

    out: HoursOfOperationOverrideList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.hours_of_operation_override._deserialize_json(item)
        )
    return out
