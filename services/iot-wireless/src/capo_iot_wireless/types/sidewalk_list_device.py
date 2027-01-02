"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkListDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.amazon_id
    import capo_iot_wireless.types.device_certificate_list
    import capo_iot_wireless.types.device_profile_id
    import capo_iot_wireless.types.sidewalk_id
    import capo_iot_wireless.types.sidewalk_manufacturing_sn
    import capo_iot_wireless.types.sidewalk_positioning
    import capo_iot_wireless.types.wireless_device_sidewalk_status


class SidewalkListDevice(TypedDict, closed=True):
    amazon_id: NotRequired["capo_iot_wireless.types.amazon_id.AmazonId"]
    """<p>The Sidewalk Amazon ID.</p>"""
    sidewalk_id: NotRequired["capo_iot_wireless.types.sidewalk_id.SidewalkId"]
    """<p>The sidewalk device identification.</p>"""
    sidewalk_manufacturing_sn: NotRequired[
        "capo_iot_wireless.types.sidewalk_manufacturing_sn.SidewalkManufacturingSn"
    ]
    """<p>The Sidewalk manufacturing series number.</p>"""
    device_certificates: NotRequired[
        "capo_iot_wireless.types.device_certificate_list.DeviceCertificateList"
    ]
    """<p>The sidewalk device certificates for Ed25519 and P256r1.</p>"""
    device_profile_id: NotRequired[
        "capo_iot_wireless.types.device_profile_id.DeviceProfileId"
    ]
    """<p>Sidewalk object used by list functions.</p>"""
    status: NotRequired[
        "capo_iot_wireless.types.wireless_device_sidewalk_status.WirelessDeviceSidewalkStatus"
    ]
    """<p>The status of the Sidewalk devices, such as provisioned or registered.</p>"""
    positioning: NotRequired[
        "capo_iot_wireless.types.sidewalk_positioning.SidewalkPositioning"
    ]
    """<p>The Positioning object of the Sidewalk device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SidewalkListDevice:
    out: SidewalkListDevice = {}  # type: ignore[typeddict-item]
    if data.get("AmazonId") is not None:
        out["amazon_id"] = data["AmazonId"]
    if data.get("SidewalkId") is not None:
        out["sidewalk_id"] = data["SidewalkId"]
    if data.get("SidewalkManufacturingSn") is not None:
        out["sidewalk_manufacturing_sn"] = data["SidewalkManufacturingSn"]
    if data.get("DeviceCertificates") is not None:
        import capo_iot_wireless.types.device_certificate_list

        out["device_certificates"] = (
            capo_iot_wireless.types.device_certificate_list._deserialize_json(
                data["DeviceCertificates"]
            )
        )
    if data.get("DeviceProfileId") is not None:
        out["device_profile_id"] = data["DeviceProfileId"]
    if data.get("Status") is not None:
        import capo_iot_wireless.types.wireless_device_sidewalk_status

        out["status"] = (
            capo_iot_wireless.types.wireless_device_sidewalk_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("Positioning") is not None:
        import capo_iot_wireless.types.sidewalk_positioning

        out["positioning"] = (
            capo_iot_wireless.types.sidewalk_positioning._deserialize_json(
                data["Positioning"]
            )
        )
    return out
