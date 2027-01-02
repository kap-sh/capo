"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfCloudWatchAlarmTemplateSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.cloud_watch_alarm_template_summary

__listOfCloudWatchAlarmTemplateSummary: TypeAlias = list[
    "capo_medialive.types.cloud_watch_alarm_template_summary.CloudWatchAlarmTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCloudWatchAlarmTemplateSummary:
    import capo_medialive.types.cloud_watch_alarm_template_summary

    out: __listOfCloudWatchAlarmTemplateSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.cloud_watch_alarm_template_summary._deserialize_json(
                item
            )
        )
    return out
