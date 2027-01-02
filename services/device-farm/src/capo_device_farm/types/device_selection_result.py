"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceSelectionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_filters
    import capo_device_farm.types.integer


class DeviceSelectionResult(TypedDict, closed=True):
    filters: NotRequired["capo_device_farm.types.device_filters.DeviceFilters"]
    """<p>The filters in a device selection result.</p>"""
    matched_devices_count: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of devices that matched the device filter selection criteria.</p>"""
    max_devices: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The maximum number of devices to be selected by a device filter and included in a test run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceSelectionResult:
    out: DeviceSelectionResult = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_device_farm.types.device_filters

        out["filters"] = (
            capo_device_farm.types.device_filters._deserialize_aws_json_1_1(
                data["filters"]
            )
        )
    if data.get("matchedDevicesCount") is not None:
        out["matched_devices_count"] = data["matchedDevicesCount"]
    if data.get("maxDevices") is not None:
        out["max_devices"] = data["maxDevices"]
    return out
