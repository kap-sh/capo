"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkFirewallAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_firewall_association

NetworkFirewallAssociationSet: TypeAlias = list[
    "capo_ec2.types.network_firewall_association.NetworkFirewallAssociation"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkFirewallAssociationSet:
    import capo_ec2.types.network_firewall_association

    out: NetworkFirewallAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_firewall_association._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkFirewallAssociationSet:
    import capo_ec2.types.network_firewall_association

    out: NetworkFirewallAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_firewall_association._deserialize_ec2_query(child)
        )
    return out
