"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfCloudWatchAlarmTemplateGroupSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.cloud_watch_alarm_template_group_summary

__listOfCloudWatchAlarmTemplateGroupSummary: TypeAlias = list[
    "capo_medialive.types.cloud_watch_alarm_template_group_summary.CloudWatchAlarmTemplateGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfCloudWatchAlarmTemplateGroupSummary:
    import capo_medialive.types.cloud_watch_alarm_template_group_summary

    out: __listOfCloudWatchAlarmTemplateGroupSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.cloud_watch_alarm_template_group_summary._deserialize_json(
                item
            )
        )
    return out
