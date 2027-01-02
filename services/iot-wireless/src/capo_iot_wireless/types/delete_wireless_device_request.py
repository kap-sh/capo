"""Generated from Smithy shape ``com.amazonaws.iotwireless#DeleteWirelessDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_device_id


class DeleteWirelessDeviceRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"
    """<p>The ID of the resource to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWirelessDeviceRequest) -> dict:
    out: dict = {}
    return out
