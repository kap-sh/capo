"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#ListAlarmsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.alarm_summaries
    import capo_iot_events_data.types.next_token


class ListAlarmsResponse(TypedDict, closed=True):
    alarm_summaries: NotRequired[
        "capo_iot_events_data.types.alarm_summaries.AlarmSummaries"
    ]
    """<p>A list that summarizes each alarm.</p>"""
    next_token: NotRequired["capo_iot_events_data.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results, or <code>null</code> if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAlarmsResponse:
    out: ListAlarmsResponse = {}  # type: ignore[typeddict-item]
    if data.get("alarmSummaries") is not None:
        import capo_iot_events_data.types.alarm_summaries

        out["alarm_summaries"] = (
            capo_iot_events_data.types.alarm_summaries._deserialize_json(
                data["alarmSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
