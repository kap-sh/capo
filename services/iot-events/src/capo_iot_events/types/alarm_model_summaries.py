"""Generated from Smithy shape ``com.amazonaws.iotevents#AlarmModelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_model_summary

AlarmModelSummaries: TypeAlias = list[
    "capo_iot_events.types.alarm_model_summary.AlarmModelSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlarmModelSummaries:
    import capo_iot_events.types.alarm_model_summary

    out: AlarmModelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_events.types.alarm_model_summary._deserialize_json(item))
    return out
