"""Generated from Smithy shape ``com.amazonaws.panorama#DeleteDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_panorama.types.device_id


class DeleteDeviceResponse(TypedDict, closed=True):
    device_id: NotRequired["capo_panorama.types.device_id.DeviceId"]
    """<p>The device's ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteDeviceResponse:
    out: DeleteDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    return out
