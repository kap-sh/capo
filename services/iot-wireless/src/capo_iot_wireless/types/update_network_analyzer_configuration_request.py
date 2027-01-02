"""Generated from Smithy shape ``com.amazonaws.iotwireless#UpdateNetworkAnalyzerConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.description
    import capo_iot_wireless.types.network_analyzer_configuration_name
    import capo_iot_wireless.types.network_analyzer_multicast_group_list
    import capo_iot_wireless.types.trace_content
    import capo_iot_wireless.types.wireless_device_list
    import capo_iot_wireless.types.wireless_gateway_list


class UpdateNetworkAnalyzerConfigurationRequest(TypedDict, closed=True):
    configuration_name: "capo_iot_wireless.types.network_analyzer_configuration_name.NetworkAnalyzerConfigurationName"
    trace_content: NotRequired["capo_iot_wireless.types.trace_content.TraceContent"]
    wireless_devices_to_add: NotRequired[
        "capo_iot_wireless.types.wireless_device_list.WirelessDeviceList"
    ]
    """<p>Wireless device resources to add to the network analyzer configuration. Provide the <code>WirelessDeviceId</code> of the resource to add in the input array.</p>"""
    wireless_devices_to_remove: NotRequired[
        "capo_iot_wireless.types.wireless_device_list.WirelessDeviceList"
    ]
    """<p>Wireless device resources to remove from the network analyzer configuration. Provide the <code>WirelessDeviceId</code> of the resources to remove in the input array.</p>"""
    wireless_gateways_to_add: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_list.WirelessGatewayList"
    ]
    """<p>Wireless gateway resources to add to the network analyzer configuration. Provide the <code>WirelessGatewayId</code> of the resource to add in the input array.</p>"""
    wireless_gateways_to_remove: NotRequired[
        "capo_iot_wireless.types.wireless_gateway_list.WirelessGatewayList"
    ]
    """<p>Wireless gateway resources to remove from the network analyzer configuration. Provide the <code>WirelessGatewayId</code> of the resources to remove in the input array.</p>"""
    description: NotRequired["capo_iot_wireless.types.description.Description"]
    multicast_groups_to_add: NotRequired[
        "capo_iot_wireless.types.network_analyzer_multicast_group_list.NetworkAnalyzerMulticastGroupList"
    ]
    """<p>Multicast group resources to add to the network analyzer configuration. Provide the <code>MulticastGroupId</code> of the resource to add in the input array.</p>"""
    multicast_groups_to_remove: NotRequired[
        "capo_iot_wireless.types.network_analyzer_multicast_group_list.NetworkAnalyzerMulticastGroupList"
    ]
    """<p>Multicast group resources to remove from the network analyzer configuration. Provide the <code>MulticastGroupId</code> of the resources to remove in the input array.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateNetworkAnalyzerConfigurationRequest) -> dict:
    out: dict = {}
    if "trace_content" in value:
        import capo_iot_wireless.types.trace_content

        out["TraceContent"] = capo_iot_wireless.types.trace_content._serialize_json(
            value["trace_content"]
        )
    if "wireless_devices_to_add" in value:
        import capo_iot_wireless.types.wireless_device_list

        out["WirelessDevicesToAdd"] = (
            capo_iot_wireless.types.wireless_device_list._serialize_json(
                value["wireless_devices_to_add"]
            )
        )
    if "wireless_devices_to_remove" in value:
        import capo_iot_wireless.types.wireless_device_list

        out["WirelessDevicesToRemove"] = (
            capo_iot_wireless.types.wireless_device_list._serialize_json(
                value["wireless_devices_to_remove"]
            )
        )
    if "wireless_gateways_to_add" in value:
        import capo_iot_wireless.types.wireless_gateway_list

        out["WirelessGatewaysToAdd"] = (
            capo_iot_wireless.types.wireless_gateway_list._serialize_json(
                value["wireless_gateways_to_add"]
            )
        )
    if "wireless_gateways_to_remove" in value:
        import capo_iot_wireless.types.wireless_gateway_list

        out["WirelessGatewaysToRemove"] = (
            capo_iot_wireless.types.wireless_gateway_list._serialize_json(
                value["wireless_gateways_to_remove"]
            )
        )
    if "description" in value:
        out["Description"] = value["description"]
    if "multicast_groups_to_add" in value:
        import capo_iot_wireless.types.network_analyzer_multicast_group_list

        out["MulticastGroupsToAdd"] = (
            capo_iot_wireless.types.network_analyzer_multicast_group_list._serialize_json(
                value["multicast_groups_to_add"]
            )
        )
    if "multicast_groups_to_remove" in value:
        import capo_iot_wireless.types.network_analyzer_multicast_group_list

        out["MulticastGroupsToRemove"] = (
            capo_iot_wireless.types.network_analyzer_multicast_group_list._serialize_json(
                value["multicast_groups_to_remove"]
            )
        )
    return out
