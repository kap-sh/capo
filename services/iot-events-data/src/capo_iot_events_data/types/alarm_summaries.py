"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#AlarmSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events_data.types.alarm_summary

AlarmSummaries: TypeAlias = list[
    "capo_iot_events_data.types.alarm_summary.AlarmSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlarmSummaries:
    import capo_iot_events_data.types.alarm_summary

    out: AlarmSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events_data.types.alarm_summary._deserialize_json(item))
    return out
