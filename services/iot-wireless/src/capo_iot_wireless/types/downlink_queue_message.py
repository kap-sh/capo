"""Generated from Smithy shape ``com.amazonaws.iotwireless#DownlinkQueueMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.iso_date_time_string
    import capo_iot_wireless.types.lo_ra_wan_send_data_to_device
    import capo_iot_wireless.types.message_id
    import capo_iot_wireless.types.transmit_mode


class DownlinkQueueMessage(TypedDict, closed=True):
    message_id: NotRequired["capo_iot_wireless.types.message_id.MessageId"]
    """<p> The message ID assigned by IoT Wireless to each downlink message, which helps identify the message.</p>"""
    transmit_mode: NotRequired["capo_iot_wireless.types.transmit_mode.TransmitMode"]
    """<p>The transmit mode to use for sending data to the wireless device. This can be <code>0</code> for UM (unacknowledge mode) or <code>1</code> for AM (acknowledge mode).</p>"""
    received_at: NotRequired[
        "capo_iot_wireless.types.iso_date_time_string.ISODateTimeString"
    ]
    """<p>The time at which Iot Wireless received the downlink message.</p>"""
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_send_data_to_device.LoRaWANSendDataToDevice"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DownlinkQueueMessage:
    out: DownlinkQueueMessage = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("TransmitMode") is not None:
        out["transmit_mode"] = data["TransmitMode"]
    if data.get("ReceivedAt") is not None:
        out["received_at"] = data["ReceivedAt"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_send_data_to_device

        out["lo_ra_wan"] = (
            capo_iot_wireless.types.lo_ra_wan_send_data_to_device._deserialize_json(
                data["LoRaWAN"]
            )
        )
    return out
