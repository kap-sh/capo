"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchAlarmActionErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.batch_alarm_action_error_entry

BatchAlarmActionErrorEntries: TypeAlias = list[
    "capo_iot_events_data.types.batch_alarm_action_error_entry.BatchAlarmActionErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchAlarmActionErrorEntries:
    import capo_iot_events_data.types.batch_alarm_action_error_entry

    out: BatchAlarmActionErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_events_data.types.batch_alarm_action_error_entry._deserialize_json(
                item
            )
        )
    return out
