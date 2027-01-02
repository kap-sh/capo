"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#IgwFirewallConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.default_subnet_connectivity
    import capo_network_security_manager.types.subnet_connectivity_override_list


class IgwFirewallConfig(TypedDict, closed=True):
    default_subnet_connectivity: NotRequired[
        "capo_network_security_manager.types.default_subnet_connectivity.DefaultSubnetConnectivity"
    ]
    """<p>The default internet connectivity treatment that AWS Network Security Manager applies to subnets in scope, unless a subnet connectivity override applies. Required for Network Firewall automated internet firewall policies. Valid values:</p> <ul> <li> <p> <code>flexible</code> – Sets the connectivity for each network interface in the subnet based on whether it is associated with a public IP address. A network interface with a public IP address gets bidirectional internet connectivity. A network interface without a public IP address gets outbound-only connectivity. All traffic is inspected against your firewall rules.</p> </li> <li> <p> <code>bidirectional</code> – Provides bidirectional internet connectivity to every network interface that has a public IP association. Any network interface without a public IP cannot communicate with the internet unless a NAT device is explicitly inserted in the path. All inbound and outbound traffic is inspected against your firewall rules.</p> </li> <li> <p> <code>outbound-only</code> – Provides egress-only connectivity for all network interfaces in the subnet. All outbound traffic and inbound responses are inspected against your firewall rules. Unsolicited inbound connections are dropped. For IPv4 traffic, the Network Firewall automated internet firewall performs NAT.</p> </li> </ul>"""
    subnet_connectivity_overrides: NotRequired[
        "capo_network_security_manager.types.subnet_connectivity_override_list.SubnetConnectivityOverrideList"
    ]
    """<p>An ordered list of overrides that apply a different connectivity treatment to the subnets that a scope selects. When a subnet matches more than one override, the first matching override in the list applies. You can specify at most one override for each connectivity type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IgwFirewallConfig) -> dict:
    out: dict = {}
    if "default_subnet_connectivity" in value:
        import capo_network_security_manager.types.default_subnet_connectivity

        out["defaultSubnetConnectivity"] = (
            capo_network_security_manager.types.default_subnet_connectivity._serialize_json(
                value["default_subnet_connectivity"]
            )
        )
    if "subnet_connectivity_overrides" in value:
        import capo_network_security_manager.types.subnet_connectivity_override_list

        out["subnetConnectivityOverrides"] = (
            capo_network_security_manager.types.subnet_connectivity_override_list._serialize_json(
                value["subnet_connectivity_overrides"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IgwFirewallConfig:
    out: IgwFirewallConfig = {}  # type: ignore[typeddict-item]
    if data.get("defaultSubnetConnectivity") is not None:
        import capo_network_security_manager.types.default_subnet_connectivity

        out["default_subnet_connectivity"] = (
            capo_network_security_manager.types.default_subnet_connectivity._deserialize_json(
                data["defaultSubnetConnectivity"]
            )
        )
    if data.get("subnetConnectivityOverrides") is not None:
        import capo_network_security_manager.types.subnet_connectivity_override_list

        out["subnet_connectivity_overrides"] = (
            capo_network_security_manager.types.subnet_connectivity_override_list._deserialize_json(
                data["subnetConnectivityOverrides"]
            )
        )
    return out
