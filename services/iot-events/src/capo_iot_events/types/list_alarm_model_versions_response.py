"""Generated from Smithy shape ``com.amazonaws.iotevents#ListAlarmModelVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_model_version_summaries
    import capo_iot_events.types.next_token


class ListAlarmModelVersionsResponse(TypedDict, closed=True):
    alarm_model_version_summaries: NotRequired[
        "capo_iot_events.types.alarm_model_version_summaries.AlarmModelVersionSummaries"
    ]
    """<p>A list that summarizes each alarm model version.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAlarmModelVersionsResponse:
    out: ListAlarmModelVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("alarmModelVersionSummaries") is not None:
        import capo_iot_events.types.alarm_model_version_summaries

        out["alarm_model_version_summaries"] = (
            capo_iot_events.types.alarm_model_version_summaries._deserialize_json(
                data["alarmModelVersionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
