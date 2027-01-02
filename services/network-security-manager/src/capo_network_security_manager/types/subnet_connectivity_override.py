"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#SubnetConnectivityOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.subnet_connectivity
    import capo_network_security_manager.types.subnet_connectivity_scope_arn_list


class SubnetConnectivityOverride(TypedDict, closed=True):
    connectivity_type: (
        "capo_network_security_manager.types.subnet_connectivity.SubnetConnectivity"
    )
    """<p>The connectivity treatment to apply to the selected subnets. You select both the override value as well as the subnets they apply to. The Network Firewall automated internet firewall applies the override value to the specified subnets, and applies the default connectivity to the rest of the subnets. Valid values:</p> <ul> <li> <p> <code>flexible</code> – Sets the connectivity for each network interface in the subnet based on whether it is associated with a public IP address. A network interface with a public IP address gets bidirectional internet connectivity. A network interface without a public IP address gets outbound-only connectivity. All traffic is inspected against your firewall rules.</p> </li> <li> <p> <code>bidirectional</code> – Provides bidirectional internet connectivity to every network interface that has a public IP association. Any network interface without a public IP cannot communicate with the internet unless a NAT device is explicitly inserted in the path. All inbound and outbound traffic is inspected against your firewall rules.</p> </li> <li> <p> <code>outbound-only</code> – Provides egress-only connectivity for all network interfaces in the subnet. All outbound traffic and inbound responses are inspected against your firewall rules. Unsolicited inbound connections are dropped. For IPv4 traffic, the Network Firewall automated internet firewall performs NAT.</p> </li> <li> <p> <code>exclude</code> – The Network Firewall automated internet firewall doesn't inspect traffic for the selected subnets. The subnets bypass the firewall entirely, and their traffic passes directly through the internet gateway. You can specify this value only in an override, not as the <code>defaultSubnetConnectivity</code>.</p> </li> </ul>"""
    scopes: "capo_network_security_manager.types.subnet_connectivity_scope_arn_list.SubnetConnectivityScopeArnList"
    """<p>A list that contains the Amazon Resource Name (ARN) of the scope that selects the subnets to override. The list must contain exactly one scope ARN. The deployment determines which accounts are in scope, and the referenced scope selects subnets within those accounts.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetConnectivityOverride) -> dict:
    out: dict = {}
    import capo_network_security_manager.types.subnet_connectivity

    out["connectivityType"] = (
        capo_network_security_manager.types.subnet_connectivity._serialize_json(
            value["connectivity_type"]
        )
    )
    import capo_network_security_manager.types.subnet_connectivity_scope_arn_list

    out["scopes"] = (
        capo_network_security_manager.types.subnet_connectivity_scope_arn_list._serialize_json(
            value["scopes"]
        )
    )
    return out


def _deserialize_json(data: dict) -> SubnetConnectivityOverride:
    out: SubnetConnectivityOverride = {}  # type: ignore[typeddict-item]
    if data.get("connectivityType") is not None:
        import capo_network_security_manager.types.subnet_connectivity

        out["connectivity_type"] = (
            capo_network_security_manager.types.subnet_connectivity._deserialize_json(
                data["connectivityType"]
            )
        )
    else:
        import typing

        out["connectivity_type"] = typing.cast(
            "capo_network_security_manager.types.subnet_connectivity.SubnetConnectivity",
            "",
        )
    if data.get("scopes") is not None:
        import capo_network_security_manager.types.subnet_connectivity_scope_arn_list

        out["scopes"] = (
            capo_network_security_manager.types.subnet_connectivity_scope_arn_list._deserialize_json(
                data["scopes"]
            )
        )
    else:
        out["scopes"] = []
    return out
