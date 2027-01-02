"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetWirelessGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.lo_ra_wan_gateway
    import capo_iot_wireless.types.thing_arn
    import capo_iot_wireless.types.thing_name
    import capo_iot_wireless.types.wireless_gateway_arn
    import capo_iot_wireless.types.wireless_gateway_id
    import capo_iot_wireless.types.wireless_gateway_name


class GetWirelessGatewayResponse(TypedDict, closed=True):
    name: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_name.WirelessGatewayName"
    ]
    """<p>The name of the resource.</p>"""
    id: NotRequired["capo_iot_wireless.types.wireless_gateway_id.WirelessGatewayId"]
    """<p>The ID of the wireless gateway.</p>"""
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    """<p>The description of the resource.</p>"""
    lo_ra_wan: NotRequired["capo_iot_wireless.types.lo_ra_wan_gateway.LoRaWANGateway"]
    """<p>Information about the wireless gateway.</p>"""
    arn: NotRequired["capo_iot_wireless.types.wireless_gateway_arn.WirelessGatewayArn"]
    """<p>The Amazon Resource Name of the resource.</p>"""
    thing_name: NotRequired["capo_iot_wireless.types.thing_name.ThingName"]
    """<p>The name of the thing associated with the wireless gateway. The value is empty if a thing isn't associated with the gateway.</p>"""
    thing_arn: NotRequired["capo_iot_wireless.types.thing_arn.ThingArn"]
    """<p>The ARN of the thing associated with the wireless gateway.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWirelessGatewayResponse:
    out: GetWirelessGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LoRaWAN") is not None:
        import capo_iot_wireless.types.lo_ra_wan_gateway

        out["lo_ra_wan"] = capo_iot_wireless.types.lo_ra_wan_gateway._deserialize_json(
            data["LoRaWAN"]
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("ThingName") is not None:
        out["thing_name"] = data["ThingName"]
    if data.get("ThingArn") is not None:
        out["thing_arn"] = data["ThingArn"]
    return out
