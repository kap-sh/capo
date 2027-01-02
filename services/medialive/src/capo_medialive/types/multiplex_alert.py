"""Generated from Smithy shape ``com.amazonaws.medialive#MultiplexAlert``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.multiplex_alert_state


class MultiplexAlert(TypedDict, closed=True):
    alert_type: NotRequired["capo_medialive.types.__string.__string"]
    """The type of the alert"""
    cleared_timestamp: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """The time when the alert was cleared"""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The unique ID for this alert instance"""
    message: NotRequired["capo_medialive.types.__string.__string"]
    """The user facing alert message which can have more context"""
    pipeline_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the pipeline this alert is associated with"""
    set_timestamp: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """The time when the alert was set"""
    state: NotRequired["capo_medialive.types.multiplex_alert_state.MultiplexAlertState"]
    """The state of the alert"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MultiplexAlert:
    out: MultiplexAlert = {}  # type: ignore[typeddict-item]
    if data.get("alertType") is not None:
        out["alert_type"] = data["alertType"]
    if data.get("clearedTimestamp") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["cleared_timestamp"] = (
            capo_medialive.types.__timestamp_iso8601._deserialize_json(
                data["clearedTimestamp"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("pipelineId") is not None:
        out["pipeline_id"] = data["pipelineId"]
    if data.get("setTimestamp") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["set_timestamp"] = (
            capo_medialive.types.__timestamp_iso8601._deserialize_json(
                data["setTimestamp"]
            )
        )
    if data.get("state") is not None:
        import capo_medialive.types.multiplex_alert_state

        out["state"] = capo_medialive.types.multiplex_alert_state._deserialize_json(
            data["state"]
        )
    return out
