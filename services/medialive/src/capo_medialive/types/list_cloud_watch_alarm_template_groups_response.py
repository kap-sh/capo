"""Generated from Smithy shape ``com.amazonaws.medialive#ListCloudWatchAlarmTemplateGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_cloud_watch_alarm_template_group_summary
    import capo_medialive.types.__string_min1_max2048


class ListCloudWatchAlarmTemplateGroupsResponse(TypedDict, closed=True):
    cloud_watch_alarm_template_groups: NotRequired[
        "capo_medialive.types.__list_of_cloud_watch_alarm_template_group_summary.__listOfCloudWatchAlarmTemplateGroupSummary"
    ]
    next_token: NotRequired[
        "capo_medialive.types.__string_min1_max2048.__stringMin1Max2048"
    ]
    """A token used to retrieve the next set of results in paginated list responses."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCloudWatchAlarmTemplateGroupsResponse:
    out: ListCloudWatchAlarmTemplateGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("cloudWatchAlarmTemplateGroups") is not None:
        import capo_medialive.types.__list_of_cloud_watch_alarm_template_group_summary

        out["cloud_watch_alarm_template_groups"] = (
            capo_medialive.types.__list_of_cloud_watch_alarm_template_group_summary._deserialize_json(
                data["cloudWatchAlarmTemplateGroups"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
