"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectionHealth``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connection_status
    import capo_networkmanager.types.connection_type
    import capo_networkmanager.types.date_time


class ConnectionHealth(TypedDict, closed=True):
    type: NotRequired["capo_networkmanager.types.connection_type.ConnectionType"]
    """<p>The connection type.</p>"""
    status: NotRequired["capo_networkmanager.types.connection_status.ConnectionStatus"]
    """<p>The connection status.</p>"""
    timestamp: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The time the status was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectionHealth:
    out: ConnectionHealth = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_networkmanager.types.connection_type

        out["type"] = capo_networkmanager.types.connection_type._deserialize_json(
            data["Type"]
        )
    if data.get("Status") is not None:
        import capo_networkmanager.types.connection_status

        out["status"] = capo_networkmanager.types.connection_status._deserialize_json(
            data["Status"]
        )
    if data.get("Timestamp") is not None:
        import capo_networkmanager.types.date_time

        out["timestamp"] = capo_networkmanager.types.date_time._deserialize_json(
            data["Timestamp"]
        )
    return out
