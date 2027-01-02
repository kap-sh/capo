"""Generated from Smithy shape ``com.amazonaws.iotwireless#CreateDeviceProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.device_profile_arn
    import capo_iot_wireless.types.device_profile_id


class CreateDeviceProfileResponse(TypedDict, closed=True):
    arn: NotRequired["capo_iot_wireless.types.device_profile_arn.DeviceProfileArn"]
    """<p>The Amazon Resource Name of the new resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.device_profile_id.DeviceProfileId"]
    """<p>The ID of the new device profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDeviceProfileResponse:
    out: CreateDeviceProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
