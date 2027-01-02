"""Generated from Smithy shape ``com.amazonaws.iotwireless#WirelessMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.lo_ra_wan_send_data_to_device
    import capo_iot_wireless.types.sidewalk_send_data_to_device


class WirelessMetadata(TypedDict, closed=True):
    lo_ra_wan: NotRequired[
        "capo_iot_wireless.types.lo_ra_wan_send_data_to_device.LoRaWANSendDataToDevice"
    ]
    """<p>LoRaWAN device info.</p>"""
    sidewalk: NotRequired[
        "capo_iot_wireless.types.sidewalk_send_data_to_device.SidewalkSendDataToDevice"
    ]
    """<p>The Sidewalk account credentials.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WirelessMetadata) -> dict:
    out: dict = {}
    if "lo_ra_wan" in value:
        import capo_iot_wireless.types.lo_ra_wan_send_data_to_device

        out["LoRaWAN"] = (
            capo_iot_wireless.types.lo_ra_wan_send_data_to_device._serialize_json(
                value["lo_ra_wan"]
            )
        )
    if "sidewalk" in value:
        import capo_iot_wireless.types.sidewalk_send_data_to_device

        out["Sidewalk"] = (
            capo_iot_wireless.types.sidewalk_send_data_to_device._serialize_json(
                value["sidewalk"]
            )
        )
    return out
