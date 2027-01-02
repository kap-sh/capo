"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetNetworkAnalyzerConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.network_analyzer_configuration_arn
    import capo_iot_wireless.types.network_analyzer_configuration_name
    import capo_iot_wireless.types.network_analyzer_multicast_group_list
    import capo_iot_wireless.types.trace_content
    import capo_iot_wireless.types.wireless_device_list
    import capo_iot_wireless.types.wireless_gateway_list


class GetNetworkAnalyzerConfigurationResponse(TypedDict, closed=True):
    trace_content: NotRequired["capo_iot_wireless.types.trace_content.TraceContent"]
    wireless_devices: NotRequired[
        "capo_iot_wireless.types.wireless_device_list.WirelessDeviceList"
    ]
    """<p>List of wireless device resources that have been added to the network analyzer configuration.</p>"""
    wireless_gateways: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_list.WirelessGatewayList"
    ]
    """<p>List of wireless gateway resources that have been added to the network analyzer configuration.</p>"""
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    arn: NotRequired[
        "capo_iot_wireless.types.network_analyzer_configuration_arn.NetworkAnalyzerConfigurationArn"
    ]
    """<p>The Amazon Resource Name of the new resource.</p>"""
    name: NotRequired[
        "capo_iot_wireless.types.network_analyzer_configuration_name.NetworkAnalyzerConfigurationName"
    ]
    multicast_groups: NotRequired[
        "capo_iot_wireless.types.network_analyzer_multicast_group_list.NetworkAnalyzerMulticastGroupList"
    ]
    """<p>List of multicast group resources that have been added to the network analyzer configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNetworkAnalyzerConfigurationResponse:
    out: GetNetworkAnalyzerConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("TraceContent") is not None:
        import capo_iot_wireless.types.trace_content

        out["trace_content"] = capo_iot_wireless.types.trace_content._deserialize_json(
            data["TraceContent"]
        )
    if data.get("WirelessDevices") is not None:
        import capo_iot_wireless.types.wireless_device_list

        out["wireless_devices"] = (
            capo_iot_wireless.types.wireless_device_list._deserialize_json(
                data["WirelessDevices"]
            )
        )
    if data.get("WirelessGateways") is not None:
        import capo_iot_wireless.types.wireless_gateway_list

        out["wireless_gateways"] = (
            capo_iot_wireless.types.wireless_gateway_list._deserialize_json(
                data["WirelessGateways"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("MulticastGroups") is not None:
        import capo_iot_wireless.types.network_analyzer_multicast_group_list

        out["multicast_groups"] = (
            capo_iot_wireless.types.network_analyzer_multicast_group_list._deserialize_json(
                data["MulticastGroups"]
            )
        )
    return out
