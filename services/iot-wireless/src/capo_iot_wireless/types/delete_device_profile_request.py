"""Generated from Smithy shape ``com.amazonaws.iotwireless#DeleteDeviceProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.device_profile_id


class DeleteDeviceProfileRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.device_profile_id.DeviceProfileId"
    """<p>The ID of the resource to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDeviceProfileRequest) -> dict:
    out: dict = {}
    return out
