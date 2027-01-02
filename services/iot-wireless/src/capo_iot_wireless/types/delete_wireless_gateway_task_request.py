"""Generated from Smithy shape ``com.amazonaws.iotwireless#DeleteWirelessGatewayTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.wireless_gateway_id


class DeleteWirelessGatewayTaskRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"
    """<p>The ID of the resource to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWirelessGatewayTaskRequest) -> dict:
    out: dict = {}
    return out
