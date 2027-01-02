"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#GetDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.device_id


class GetDeviceRequest(TypedDict, closed=True):
    id: "capo_workspaces_thin_client.types.device_id.DeviceId"
    """<p>The ID of the device for which to return information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDeviceRequest) -> dict:
    out: dict = {}
    return out
