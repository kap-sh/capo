"""Generated from Smithy shape ``com.amazonaws.connect#OperationalHours``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.operational_hour

OperationalHours: TypeAlias = list[
    "capo_connect.types.operational_hour.OperationalHour"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OperationalHours:
    import capo_connect.types.operational_hour

    out: OperationalHours = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.operational_hour._deserialize_json(item))
    return out
