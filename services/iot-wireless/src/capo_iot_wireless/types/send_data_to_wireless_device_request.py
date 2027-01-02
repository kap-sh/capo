"""Generated from Smithy shape ``com.amazonaws.iotwireless#SendDataToWirelessDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.payload_data
    import capo_iot_wireless.types.transmit_mode
    import capo_iot_wireless.types.wireless_device_id
    import capo_iot_wireless.types.wireless_metadata


class SendDataToWirelessDeviceRequest(TypedDict, closed=True):
    id: "capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"
    """<p>The ID of the wireless device to receive the data.</p>"""
    transmit_mode: "capo_iot_wireless.types.transmit_mode.TransmitMode"
    """<p>The transmit mode to use to send data to the wireless device. Can be: <code>0</code> for UM (unacknowledge mode) or <code>1</code> for AM (acknowledge mode).</p>"""
    payload_data: "capo_iot_wireless.types.payload_data.PayloadData"
    wireless_metadata: NotRequired[
        "capo_iot_wireless.types.wireless_metadata.WirelessMetadata"
    ]
    """<p>Metadata about the message request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendDataToWirelessDeviceRequest) -> dict:
    out: dict = {}
    out["TransmitMode"] = value["transmit_mode"]
    out["PayloadData"] = value["payload_data"]
    if "wireless_metadata" in value:
        import capo_iot_wireless.types.wireless_metadata

        out["WirelessMetadata"] = (
            capo_iot_wireless.types.wireless_metadata._serialize_json(
                value["wireless_metadata"]
            )
        )
    return out
