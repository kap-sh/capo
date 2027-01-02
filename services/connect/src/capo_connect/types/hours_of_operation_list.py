"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation

HoursOfOperationList: TypeAlias = list[
    "capo_connect.types.hours_of_operation.HoursOfOperation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HoursOfOperationList:
    import capo_connect.types.hours_of_operation

    out: HoursOfOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.hours_of_operation._deserialize_json(item))
    return out
