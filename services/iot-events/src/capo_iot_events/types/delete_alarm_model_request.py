"""Generated from Smithy shape ``com.amazonaws.iotevents#DeleteAlarmModelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_events.types.alarm_model_name


class DeleteAlarmModelRequest(TypedDict, closed=True):
    alarm_model_name: "capo_iot_events.types.alarm_model_name.AlarmModelName"
    """<p>The name of the alarm model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAlarmModelRequest) -> dict:
    out: dict = {}
    return out
