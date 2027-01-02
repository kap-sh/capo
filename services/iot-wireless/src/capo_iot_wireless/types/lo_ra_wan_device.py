"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.abp_v1_0_x
    import capo_iot_wireless.types.abp_v1_1
    import capo_iot_wireless.types.dev_eui
    import capo_iot_wireless.types.device_profile_id
    import capo_iot_wireless.types.f_ports
    import capo_iot_wireless.types.otaa_v1_0_x
    import capo_iot_wireless.types.otaa_v1_1
    import capo_iot_wireless.types.service_profile_id


class LoRaWANDevice(TypedDict, closed=True):
    dev_eui: NotRequired["capo_iot_wireless.types.dev_eui.DevEui"]
    """<p>The DevEUI value.</p>"""
    device_profile_id: NotRequired[
        "capo_iot_wireless.types.device_profile_id.DeviceProfileId"
    ]
    """<p>The ID of the device profile for the new wireless device.</p>"""
    service_profile_id: NotRequired[
        "capo_iot_wireless.types.service_profile_id.ServiceProfileId"
    ]
    """<p>The ID of the service profile.</p>"""
    otaa_v1_1: NotRequired["capo_iot_wireless.types.otaa_v1_1.OtaaV1_1"]
    """<p>OTAA device object for v1.1 for create APIs</p>"""
    otaa_v1_0_x: NotRequired["capo_iot_wireless.types.otaa_v1_0_x.OtaaV1_0_x"]
    """<p>OTAA device object for create APIs for v1.0.x</p>"""
    abp_v1_1: NotRequired["capo_iot_wireless.types.abp_v1_1.AbpV1_1"]
    """<p>ABP device object for create APIs for v1.1</p>"""
    abp_v1_0_x: NotRequired["capo_iot_wireless.types.abp_v1_0_x.AbpV1_0_x"]
    """<p>LoRaWAN object for create APIs</p>"""
    f_ports: NotRequired["capo_iot_wireless.types.f_ports.FPorts"]


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANDevice) -> dict:
    out: dict = {}
    if "dev_eui" in value:
        out["DevEui"] = value["dev_eui"]
    if "device_profile_id" in value:
        out["DeviceProfileId"] = value["device_profile_id"]
    if "service_profile_id" in value:
        out["ServiceProfileId"] = value["service_profile_id"]
    if "otaa_v1_1" in value:
        import capo_iot_wireless.types.otaa_v1_1

        out["OtaaV1_1"] = capo_iot_wireless.types.otaa_v1_1._serialize_json(
            value["otaa_v1_1"]
        )
    if "otaa_v1_0_x" in value:
        import capo_iot_wireless.types.otaa_v1_0_x

        out["OtaaV1_0_x"] = capo_iot_wireless.types.otaa_v1_0_x._serialize_json(
            value["otaa_v1_0_x"]
        )
    if "abp_v1_1" in value:
        import capo_iot_wireless.types.abp_v1_1

        out["AbpV1_1"] = capo_iot_wireless.types.abp_v1_1._serialize_json(
            value["abp_v1_1"]
        )
    if "abp_v1_0_x" in value:
        import capo_iot_wireless.types.abp_v1_0_x

        out["AbpV1_0_x"] = capo_iot_wireless.types.abp_v1_0_x._serialize_json(
            value["abp_v1_0_x"]
        )
    if "f_ports" in value:
        import capo_iot_wireless.types.f_ports

        out["FPorts"] = capo_iot_wireless.types.f_ports._serialize_json(
            value["f_ports"]
        )
    return out


def _deserialize_json(data: dict) -> LoRaWANDevice:
    out: LoRaWANDevice = {}  # type: ignore[typeddict-item]
    if data.get("DevEui") is not None:
        out["dev_eui"] = data["DevEui"]
    if data.get("DeviceProfileId") is not None:
        out["device_profile_id"] = data["DeviceProfileId"]
    if data.get("ServiceProfileId") is not None:
        out["service_profile_id"] = data["ServiceProfileId"]
    if data.get("OtaaV1_1") is not None:
        import capo_iot_wireless.types.otaa_v1_1

        out["otaa_v1_1"] = capo_iot_wireless.types.otaa_v1_1._deserialize_json(
            data["OtaaV1_1"]
        )
    if data.get("OtaaV1_0_x") is not None:
        import capo_iot_wireless.types.otaa_v1_0_x

        out["otaa_v1_0_x"] = capo_iot_wireless.types.otaa_v1_0_x._deserialize_json(
            data["OtaaV1_0_x"]
        )
    if data.get("AbpV1_1") is not None:
        import capo_iot_wireless.types.abp_v1_1

        out["abp_v1_1"] = capo_iot_wireless.types.abp_v1_1._deserialize_json(
            data["AbpV1_1"]
        )
    if data.get("AbpV1_0_x") is not None:
        import capo_iot_wireless.types.abp_v1_0_x

        out["abp_v1_0_x"] = capo_iot_wireless.types.abp_v1_0_x._deserialize_json(
            data["AbpV1_0_x"]
        )
    if data.get("FPorts") is not None:
        import capo_iot_wireless.types.f_ports

        out["f_ports"] = capo_iot_wireless.types.f_ports._deserialize_json(
            data["FPorts"]
        )
    return out
