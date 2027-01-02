"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#TimerDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.timer_definition

TimerDefinitions: TypeAlias = list[
    "capo_iot_events_data.types.timer_definition.TimerDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TimerDefinitions) -> list:
    import capo_iot_events_data.types.timer_definition

    out: list = []
    for item in value:
        out.append(capo_iot_events_data.types.timer_definition._serialize_json(item))
    return out
