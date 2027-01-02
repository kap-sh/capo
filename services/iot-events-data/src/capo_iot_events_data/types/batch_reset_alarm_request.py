"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchResetAlarmRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.reset_alarm_action_requests


class BatchResetAlarmRequest(TypedDict, closed=True):
    reset_action_requests: "capo_iot_events_data.types.reset_alarm_action_requests.ResetAlarmActionRequests"
    """<p>The list of reset action requests. You can specify up to 10 requests per operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchResetAlarmRequest) -> dict:
    out: dict = {}
    import capo_iot_events_data.types.reset_alarm_action_requests

    out["resetActionRequests"] = (
        capo_iot_events_data.types.reset_alarm_action_requests._serialize_json(
            value["reset_action_requests"]
        )
    )
    return out
