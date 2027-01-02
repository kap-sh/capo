"""Generated from Smithy shape ``com.amazonaws.medialive#InputDeviceHdSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__double
    import capo_medialive.types.__integer
    import capo_medialive.types.input_device_active_input
    import capo_medialive.types.input_device_configured_input
    import capo_medialive.types.input_device_scan_type
    import capo_medialive.types.input_device_state


class InputDeviceHdSettings(TypedDict, closed=True):
    active_input: NotRequired[
        "capo_medialive.types.input_device_active_input.InputDeviceActiveInput"
    ]
    """If you specified Auto as the configured input, specifies which of the sources is currently active (SDI or HDMI)."""
    configured_input: NotRequired[
        "capo_medialive.types.input_device_configured_input.InputDeviceConfiguredInput"
    ]
    """The source at the input device that is currently active. You can specify this source."""
    device_state: NotRequired[
        "capo_medialive.types.input_device_state.InputDeviceState"
    ]
    """The state of the input device."""
    framerate: NotRequired["capo_medialive.types.__double.__double"]
    """The frame rate of the video source."""
    height: NotRequired["capo_medialive.types.__integer.__integer"]
    """The height of the video source, in pixels."""
    max_bitrate: NotRequired["capo_medialive.types.__integer.__integer"]
    """The current maximum bitrate for ingesting this source, in bits per second. You can specify this maximum."""
    scan_type: NotRequired[
        "capo_medialive.types.input_device_scan_type.InputDeviceScanType"
    ]
    """The scan type of the video source."""
    width: NotRequired["capo_medialive.types.__integer.__integer"]
    """The width of the video source, in pixels."""
    latency_ms: NotRequired["capo_medialive.types.__integer.__integer"]
    """The Link device's buffer size (latency) in milliseconds (ms). You can specify this value."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDeviceHdSettings:
    out: InputDeviceHdSettings = {}  # type: ignore[typeddict-item]
    if data.get("activeInput") is not None:
        import capo_medialive.types.input_device_active_input

        out["active_input"] = (
            capo_medialive.types.input_device_active_input._deserialize_json(
                data["activeInput"]
            )
        )
    if data.get("configuredInput") is not None:
        import capo_medialive.types.input_device_configured_input

        out["configured_input"] = (
            capo_medialive.types.input_device_configured_input._deserialize_json(
                data["configuredInput"]
            )
        )
    if data.get("deviceState") is not None:
        import capo_medialive.types.input_device_state

        out["device_state"] = capo_medialive.types.input_device_state._deserialize_json(
            data["deviceState"]
        )
    if data.get("framerate") is not None:
        out["framerate"] = float(data["framerate"])
    if data.get("height") is not None:
        out["height"] = data["height"]
    if data.get("maxBitrate") is not None:
        out["max_bitrate"] = data["maxBitrate"]
    if data.get("scanType") is not None:
        import capo_medialive.types.input_device_scan_type

        out["scan_type"] = (
            capo_medialive.types.input_device_scan_type._deserialize_json(
                data["scanType"]
            )
        )
    if data.get("width") is not None:
        out["width"] = data["width"]
    if data.get("latencyMs") is not None:
        out["latency_ms"] = data["latencyMs"]
    return out
