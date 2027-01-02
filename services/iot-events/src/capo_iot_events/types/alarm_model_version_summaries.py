"""Generated from Smithy shape ``com.amazonaws.iotevents#AlarmModelVersionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_model_version_summary

AlarmModelVersionSummaries: TypeAlias = list[
    "capo_iot_events.types.alarm_model_version_summary.AlarmModelVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlarmModelVersionSummaries:
    import capo_iot_events.types.alarm_model_version_summary

    out: AlarmModelVersionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_events.types.alarm_model_version_summary._deserialize_json(item)
        )
    return out
