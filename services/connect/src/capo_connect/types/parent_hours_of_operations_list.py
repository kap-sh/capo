"""Generated from Smithy shape ``com.amazonaws.connect#ParentHoursOfOperationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operations_identifier

ParentHoursOfOperationsList: TypeAlias = list[
    "capo_connect.types.hours_of_operations_identifier.HoursOfOperationsIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParentHoursOfOperationsList:
    import capo_connect.types.hours_of_operations_identifier

    out: ParentHoursOfOperationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.hours_of_operations_identifier._deserialize_json(item)
        )
    return out
