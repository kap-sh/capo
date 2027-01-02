"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkDeviceMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.battery_level
    import capo_iot_wireless.types.device_state
    import capo_iot_wireless.types.event
    import capo_iot_wireless.types.integer


class SidewalkDeviceMetadata(TypedDict, closed=True):
    rssi: NotRequired["capo_iot_wireless.types.integer.Integer"]
    """<p>The RSSI value.</p>"""
    battery_level: NotRequired["capo_iot_wireless.types.battery_level.BatteryLevel"]
    """<p>Sidewalk device battery level.</p>"""
    event: NotRequired["capo_iot_wireless.types.event.Event"]
    """<p>Sidewalk device status notification.</p>"""
    device_state: NotRequired["capo_iot_wireless.types.device_state.DeviceState"]
    """<p>Device state defines the device status of sidewalk device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SidewalkDeviceMetadata:
    out: SidewalkDeviceMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Rssi") is not None:
        out["rssi"] = data["Rssi"]
    if data.get("BatteryLevel") is not None:
        import capo_iot_wireless.types.battery_level

        out["battery_level"] = capo_iot_wireless.types.battery_level._deserialize_json(
            data["BatteryLevel"]
        )
    if data.get("Event") is not None:
        import capo_iot_wireless.types.event

        out["event"] = capo_iot_wireless.types.event._deserialize_json(data["Event"])
    if data.get("DeviceState") is not None:
        import capo_iot_wireless.types.device_state

        out["device_state"] = capo_iot_wireless.types.device_state._deserialize_json(
            data["DeviceState"]
        )
    return out
