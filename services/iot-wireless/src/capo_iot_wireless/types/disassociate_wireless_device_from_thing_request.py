"""Generated from Smithy shape ``com.amazonaws.iotwireless#DisassociateWirelessDeviceFromThingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_device_id


class DisassociateWirelessDeviceFromThingRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"
    """<p>The ID of the resource to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateWirelessDeviceFromThingRequest) -> dict:
    out: dict = {}
    return out
