"""Generated from Smithy shape ``com.amazonaws.ioteventsdata#BatchAcknowledgeAlarmResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_events_data.types.batch_alarm_action_error_entries


class BatchAcknowledgeAlarmResponse(TypedDict, closed=True):
    error_entries: NotRequired[
        "capo_iot_events_data.types.batch_alarm_action_error_entries.BatchAlarmActionErrorEntries"
    ]
    """<p>A list of errors associated with the request, or <code>null</code> if there are no errors. Each error entry contains an entry ID that helps you identify the entry that failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAcknowledgeAlarmResponse:
    out: BatchAcknowledgeAlarmResponse = {}  # type: ignore[typeddict-item]
    if data.get("errorEntries") is not None:
        import capo_iot_events_data.types.batch_alarm_action_error_entries

        out["error_entries"] = (
            capo_iot_events_data.types.batch_alarm_action_error_entries._deserialize_json(
                data["errorEntries"]
            )
        )
    return out
