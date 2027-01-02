"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#GetManagedThingConnectivityDataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.connectivity_status
    import capo_iot_managed_integrations.types.connectivity_timestamp
    import capo_iot_managed_integrations.types.disconnect_reason_value
    import capo_iot_managed_integrations.types.managed_thing_id


class GetManagedThingConnectivityDataResponse(TypedDict, closed=True):
    managed_thing_id: NotRequired[
        "capo_iot_managed_integrations.types.managed_thing_id.ManagedThingId"
    ]
    """<p>The id of a managed thing.</p>"""
    connected: NotRequired[
        "capo_iot_managed_integrations.types.connectivity_status.ConnectivityStatus"
    ]
    """<p>The connectivity status for a managed thing.</p>"""
    timestamp: NotRequired[
        "capo_iot_managed_integrations.types.connectivity_timestamp.ConnectivityTimestamp"
    ]
    """<p>The timestamp value of when the connectivity status for a managed thing was last taken.</p>"""
    disconnect_reason: NotRequired[
        "capo_iot_managed_integrations.types.disconnect_reason_value.DisconnectReasonValue"
    ]
    """<p>The reason for the connectivity disconnect with the managed thing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetManagedThingConnectivityDataResponse:
    out: GetManagedThingConnectivityDataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedThingId") is not None:
        out["managed_thing_id"] = data["ManagedThingId"]
    if data.get("Connected") is not None:
        out["connected"] = data["Connected"]
    if data.get("Timestamp") is not None:
        import capo_iot_managed_integrations.types.connectivity_timestamp

        out["timestamp"] = (
            capo_iot_managed_integrations.types.connectivity_timestamp._deserialize_json(
                data["Timestamp"]
            )
        )
    if data.get("DisconnectReason") is not None:
        import capo_iot_managed_integrations.types.disconnect_reason_value

        out["disconnect_reason"] = (
            capo_iot_managed_integrations.types.disconnect_reason_value._deserialize_json(
                data["DisconnectReason"]
            )
        )
    return out
