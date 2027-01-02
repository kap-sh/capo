"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DestinationPortMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.custom_routing_destination_traffic_state
    import capo_global_accelerator.types.generic_string
    import capo_global_accelerator.types.ip_address_type
    import capo_global_accelerator.types.socket_address
    import capo_global_accelerator.types.socket_addresses


class DestinationPortMapping(TypedDict, closed=True):
    accelerator_arn: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Resource Name (ARN) of the custom routing accelerator that you have port mappings for.</p>"""
    accelerator_socket_addresses: NotRequired[
        "capo_global_accelerator.types.socket_addresses.SocketAddresses"
    ]
    """<p>The IP address/port combinations (sockets) that map to a given destination socket address.</p>"""
    endpoint_group_arn: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Resource Name (ARN) of the endpoint group.</p>"""
    endpoint_id: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The ID for the virtual private cloud (VPC) subnet.</p>"""
    endpoint_group_region: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Web Services Region for the endpoint group.</p>"""
    destination_socket_address: NotRequired[
        "capo_global_accelerator.types.socket_address.SocketAddress"
    ]
    """<p>The endpoint IP address/port combination for traffic received on the accelerator socket address.</p>"""
    ip_address_type: NotRequired[
        "capo_global_accelerator.types.ip_address_type.IpAddressType"
    ]
    """<p>The IP address type that an accelerator supports. For a custom routing accelerator, the value must be IPV4.</p>"""
    destination_traffic_state: NotRequired[
        "capo_global_accelerator.types.custom_routing_destination_traffic_state.CustomRoutingDestinationTrafficState"
    ]
    """<p>Indicates whether or not a port mapping destination can receive traffic. The value is either ALLOW, if traffic is allowed to the destination, or DENY, if traffic is not allowed to the destination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DestinationPortMapping:
    out: DestinationPortMapping = {}  # type: ignore[typeddict-item]
    if data.get("AcceleratorArn") is not None:
        out["accelerator_arn"] = data["AcceleratorArn"]
    if data.get("AcceleratorSocketAddresses") is not None:
        import capo_global_accelerator.types.socket_addresses

        out["accelerator_socket_addresses"] = (
            capo_global_accelerator.types.socket_addresses._deserialize_aws_json_1_1(
                data["AcceleratorSocketAddresses"]
            )
        )
    if data.get("EndpointGroupArn") is not None:
        out["endpoint_group_arn"] = data["EndpointGroupArn"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("EndpointGroupRegion") is not None:
        out["endpoint_group_region"] = data["EndpointGroupRegion"]
    if data.get("DestinationSocketAddress") is not None:
        import capo_global_accelerator.types.socket_address

        out["destination_socket_address"] = (
            capo_global_accelerator.types.socket_address._deserialize_aws_json_1_1(
                data["DestinationSocketAddress"]
            )
        )
    if data.get("IpAddressType") is not None:
        import capo_global_accelerator.types.ip_address_type

        out["ip_address_type"] = (
            capo_global_accelerator.types.ip_address_type._deserialize_aws_json_1_1(
                data["IpAddressType"]
            )
        )
    if data.get("DestinationTrafficState") is not None:
        import capo_global_accelerator.types.custom_routing_destination_traffic_state

        out["destination_traffic_state"] = (
            capo_global_accelerator.types.custom_routing_destination_traffic_state._deserialize_aws_json_1_1(
                data["DestinationTrafficState"]
            )
        )
    return out
