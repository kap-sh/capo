"""Generated from Smithy shape ``com.amazonaws.iot#ThingConnectivity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.boolean
    import capo_iot.types.client_id
    import capo_iot.types.connectivity_timestamp
    import capo_iot.types.disconnect_reason
    import capo_iot.types.keep_alive_duration
    import capo_iot.types.session_expiry


class ThingConnectivity(TypedDict, closed=True):
    connected: NotRequired["capo_iot.types.boolean.Boolean"]
    """<p>True if the thing is connected to the Amazon Web Services IoT Core service; false if it is not connected.</p>"""
    timestamp: NotRequired[
        "capo_iot.types.connectivity_timestamp.ConnectivityTimestamp"
    ]
    """<p>The epoch time (in milliseconds) when the thing last connected or disconnected.</p>"""
    disconnect_reason: NotRequired["capo_iot.types.disconnect_reason.DisconnectReason"]
    """<p>The reason that the client is disconnected.</p>"""
    keep_alive_duration: NotRequired[
        "capo_iot.types.keep_alive_duration.KeepAliveDuration"
    ]
    """<p>The keep-alive interval in seconds that the client specified when establishing the connection.</p>"""
    clean_session: NotRequired["capo_iot.types.boolean.Boolean"]
    """<p>Indicates whether the client is using a clean session. Returns <code>true</code> for clean sessions.</p>"""
    session_expiry: NotRequired["capo_iot.types.session_expiry.SessionExpiry"]
    """<p>The session expiry interval in seconds for the MQTT client connection. This value indicates how long the session will remain active after the client disconnects.</p>"""
    client_id: NotRequired["capo_iot.types.client_id.ClientId"]
    """<p>The unique identifier of the MQTT client.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ThingConnectivity:
    out: ThingConnectivity = {}  # type: ignore[typeddict-item]
    if data.get("connected") is not None:
        out["connected"] = data["connected"]
    if data.get("timestamp") is not None:
        out["timestamp"] = data["timestamp"]
    if data.get("disconnectReason") is not None:
        out["disconnect_reason"] = data["disconnectReason"]
    if data.get("keepAliveDuration") is not None:
        out["keep_alive_duration"] = data["keepAliveDuration"]
    if data.get("cleanSession") is not None:
        out["clean_session"] = data["cleanSession"]
    if data.get("sessionExpiry") is not None:
        out["session_expiry"] = data["sessionExpiry"]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    return out
