"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessDeviceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.destination_name
    import capo_iot_wireless.types.lo_ra_wan_device
    import capo_iot_wireless.types.positioning_config_status
    import capo_iot_wireless.types.sidewalk_device
    import capo_iot_wireless.types.thing_arn
    import capo_iot_wireless.types.thing_name
    import capo_iot_wireless.types.wireless_device_arn
    import capo_iot_wireless.types.wireless_device_id
    import capo_iot_wireless.types.wireless_device_name
    import capo_iot_wireless.types.wireless_device_type


class GetWirelessDeviceResponse(TypedDict, closed=True):
    type: NotRequired["capo_iot_wireless.types.wireless_device_type.WirelessDeviceType"]
    """<p>The wireless device type.</p>"""
    name: NotRequired["capo_iot_wireless.types.wireless_device_name.WirelessDeviceName"]
    """<p>The name of the resource.</p>"""
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    """<p>The description of the resource.</p>"""
    destination_name: NotRequired[
        "capo_iot_wireless.types.destination_name.DestinationName"
    ]
    """<p>The name of the destination to which the device is assigned.</p>"""
    id: NotRequired["capo_iot_wireless.types.wireless_device_id.WirelessDeviceId"]
    """<p>The ID of the wireless device.</p>"""
    arn: NotRequired["capo_iot_wireless.types.wireless_device_arn.WirelessDeviceArn"]
    """<p>The Amazon Resource Name of the resource.</p>"""
    thing_name: NotRequired["capo_iot_wireless.types.thing_name.ThingName"]
    """<p>The name of the thing associated with the wireless device. The value is empty if a thing isn't associated with the device.</p>"""
    thing_arn: NotRequired["capo_iot_wireless.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing associated with the wireless device.</p>"""
    lo_ra_wan: NotRequired["capo_iot_wireless.types.lo_ra_wan_device.LoRaWANDevice"]
    """<p>Information about the wireless device.</p>"""
    sidewalk: NotRequired["capo_iot_wireless.types.sidewalk_device.SidewalkDevice"]
    """<p>Sidewalk device object.</p>"""
    positioning: NotRequired[
        "capo_iot_wireless.types.positioning_config_status.PositioningConfigStatus"
    ]
    """<p>The integration status of the Device Location feature for LoRaWAN and Sidewalk devices.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessDeviceResponse:
    out: GetWirelessDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_iot_wireless.types.wireless_device_type

        out["type"] = capo_iot_wireless.types.wireless_device_type._deserialize_json(
            data["Type"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DestinationName") is not None:
        out["destination_name"] = data["DestinationName"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ThingName") is not None:
        out["thing_name"] = data["ThingName"]
    if data.get("ThingArn") is not None:
        out["thing_arn"] = data["ThingArn"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_device

        out["lo_ra_wan"] = capo_iot_wireless.types.lo_ra_wan_device._deserialize_json(
            data["LoRaWAN"]
        )
    if data.get("Sidewalk") is not None:
        import capo_iot_wireless.types.sidewalk_device

        out["sidewalk"] = capo_iot_wireless.types.sidewalk_device._deserialize_json(
            data["Sidewalk"]
        )
    if data.get("Positioning") is not None:
        import capo_iot_wireless.types.positioning_config_status

        out["positioning"] = (
            capo_iot_wireless.types.positioning_config_status._deserialize_json(
                data["Positioning"]
            )
        )
    return out
