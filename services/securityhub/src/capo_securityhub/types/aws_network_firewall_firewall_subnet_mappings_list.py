"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsNetworkFirewallFirewallSubnetMappingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details

AwsNetworkFirewallFirewallSubnetMappingsList: TypeAlias = list[
    "capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details.AwsNetworkFirewallFirewallSubnetMappingsDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsNetworkFirewallFirewallSubnetMappingsList) -> list:
    import capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsNetworkFirewallFirewallSubnetMappingsList:
    import capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details

    out: AwsNetworkFirewallFirewallSubnetMappingsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_network_firewall_firewall_subnet_mappings_details._deserialize_json(
                item
            )
        )
    return out
