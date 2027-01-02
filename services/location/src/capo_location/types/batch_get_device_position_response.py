"""Generated from Smithy shape ``com.amazonaws.location#BatchGetDevicePositionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.batch_get_device_position_error_list
    import capo_location.types.device_position_list


class BatchGetDevicePositionResponse(TypedDict, closed=True):
    errors: "capo_location.types.batch_get_device_position_error_list.BatchGetDevicePositionErrorList"
    """<p>Contains error details for each device that failed to send its position to the tracker resource.</p>"""
    device_positions: "capo_location.types.device_position_list.DevicePositionList"
    """<p>Contains device position details such as the device ID, position, and timestamps for when the position was received and sampled.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetDevicePositionResponse:
    out: BatchGetDevicePositionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Errors") is not None:
        import capo_location.types.batch_get_device_position_error_list

        out["errors"] = (
            capo_location.types.batch_get_device_position_error_list._deserialize_json(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    if data.get("DevicePositions") is not None:
        import capo_location.types.device_position_list

        out["device_positions"] = (
            capo_location.types.device_position_list._deserialize_json(
                data["DevicePositions"]
            )
        )
    else:
        out["device_positions"] = []
    return out


def _redact_sensitive(value: BatchGetDevicePositionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "device_positions" in value:
        import capo_location.types.device_position_list

        out["device_positions"] = (
            capo_location.types.device_position_list._redact_sensitive(
                value["device_positions"]
            )
        )
    return out
