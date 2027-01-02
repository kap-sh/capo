"""Generated from Smithy shape ``com.amazonaws.medialive#ClusterAlert``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string
    import capo_medialive.types.__timestamp_iso8601
    import capo_medialive.types.cluster_alert_state


class ClusterAlert(TypedDict, closed=True):
    alert_type: NotRequired["capo_medialive.types.__string.__string"]
    """The type of the alert"""
    channel_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the channel this alert is associated with"""
    cleared_timestamp: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """The time when the alert was cleared"""
    id: NotRequired["capo_medialive.types.__string.__string"]
    """The further subtype of this alert"""
    message: NotRequired["capo_medialive.types.__string.__string"]
    """The user facing alert message which can have more context"""
    node_id: NotRequired["capo_medialive.types.__string.__string"]
    """The ID of the node this alert is associated with"""
    set_timestamp: NotRequired[
        "capo_medialive.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """The time when the alert was set"""
    state: NotRequired["capo_medialive.types.cluster_alert_state.ClusterAlertState"]
    """The state of the alert"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClusterAlert:
    out: ClusterAlert = {}  # type: ignore[typeddict-item]
    if data.get("alertType") is not None:
        out["alert_type"] = data["alertType"]
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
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
    if data.get("nodeId") is not None:
        out["node_id"] = data["nodeId"]
    if data.get("setTimestamp") is not None:
        import capo_medialive.types.__timestamp_iso8601

        out["set_timestamp"] = (
            capo_medialive.types.__timestamp_iso8601._deserialize_json(
                data["setTimestamp"]
            )
        )
    if data.get("state") is not None:
        import capo_medialive.types.cluster_alert_state

        out["state"] = capo_medialive.types.cluster_alert_state._deserialize_json(
            data["state"]
        )
    return out
