"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchSnoozeAlarmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.snooze_alarm_action_requests


class BatchSnoozeAlarmRequest(TypedDict, closed=True):
    snooze_action_requests: "capo_iot_events_data.types.snooze_alarm_action_requests.SnoozeAlarmActionRequests"
    """<p>The list of snooze action requests. You can specify up to 10 requests per operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchSnoozeAlarmRequest) -> dict:
    out: dict = {}
    import capo_iot_events_data.types.snooze_alarm_action_requests

    out["snoozeActionRequests"] = (
        capo_iot_events_data.types.snooze_alarm_action_requests._serialize_json(
            value["snooze_action_requests"]
        )
    )
    return out
