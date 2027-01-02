"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#Variables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.variable

Variables: TypeAlias = list["capo_iot_events_data.types.variable.Variable"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Variables:
    import capo_iot_events_data.types.variable

    out: Variables = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events_data.types.variable._deserialize_json(item))
    return out
