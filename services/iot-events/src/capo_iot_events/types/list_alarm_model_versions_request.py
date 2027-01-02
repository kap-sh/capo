"""Generated from Smithy shape ``com.amazonaws.iotevents#ListAlarmModelVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_model_name
    import capo_iot_events.types.max_results
    import capo_iot_events.types.next_token


class ListAlarmModelVersionsRequest(TypedDict, closed=True):
    alarm_model_name: "capo_iot_events.types.alarm_model_name.AlarmModelName"
    """<p>The name of the alarm model.</p>"""
    next_token: NotRequired["capo_iot_events.types.next_token.NextToken"]
    """<p>The token that you can use to return the next set of results.</p>"""
    max_results: NotRequired["capo_iot_events.types.max_results.MaxResults"]
    """<p>The maximum number of results to be returned per request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAlarmModelVersionsRequest) -> dict:
    out: dict = {}
    return out
