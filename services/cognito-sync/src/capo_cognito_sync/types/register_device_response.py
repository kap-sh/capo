"""Generated from Smithy shape ``com.amazonaws.cognitosync#RegisterDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.device_id


class RegisterDeviceResponse(TypedDict, closed=True):
    device_id: NotRequired["capo_cognito_sync.types.device_id.DeviceId"]
    """<p>The unique ID generated for this device by Cognito.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterDeviceResponse:
    out: RegisterDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    return out
