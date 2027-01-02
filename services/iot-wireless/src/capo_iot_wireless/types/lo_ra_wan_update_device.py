"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANUpdateDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.device_profile_id
    import capo_iot_wireless.types.service_profile_id
    import capo_iot_wireless.types.update_abp_v1_0_x
    import capo_iot_wireless.types.update_abp_v1_1
    import capo_iot_wireless.types.update_f_ports


class LoRaWANUpdateDevice(TypedDict, closed=True):
    device_profile_id: NotRequired[
        "capo_iot_wireless.types.device_profile_id.DeviceProfileId"
    ]
    """<p>The ID of the device profile for the wireless device.</p>"""
    service_profile_id: NotRequired[
        "capo_iot_wireless.types.service_profile_id.ServiceProfileId"
    ]
    """<p>The ID of the service profile.</p>"""
    abp_v1_1: NotRequired["capo_iot_wireless.types.update_abp_v1_1.UpdateAbpV1_1"]
    """<p>ABP device object for update APIs for v1.1</p>"""
    abp_v1_0_x: NotRequired["capo_iot_wireless.types.update_abp_v1_0_x.UpdateAbpV1_0_x"]
    """<p>ABP device object for update APIs for v1.0.x</p>"""
    f_ports: NotRequired["capo_iot_wireless.types.update_f_ports.UpdateFPorts"]
    """<p>FPorts object for the positioning information of the device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANUpdateDevice) -> dict:
    out: dict = {}
    if "device_profile_id" in value:
        out["DeviceProfileId"] = value["device_profile_id"]
    if "service_profile_id" in value:
        out["ServiceProfileId"] = value["service_profile_id"]
    if "abp_v1_1" in value:
        import capo_iot_wireless.types.update_abp_v1_1

        out["AbpV1_1"] = capo_iot_wireless.types.update_abp_v1_1._serialize_json(
            value["abp_v1_1"]
        )
    if "abp_v1_0_x" in value:
        import capo_iot_wireless.types.update_abp_v1_0_x

        out["AbpV1_0_x"] = capo_iot_wireless.types.update_abp_v1_0_x._serialize_json(
            value["abp_v1_0_x"]
        )
    if "f_ports" in value:
        import capo_iot_wireless.types.update_f_ports

        out["FPorts"] = capo_iot_wireless.types.update_f_ports._serialize_json(
            value["f_ports"]
        )
    return out
