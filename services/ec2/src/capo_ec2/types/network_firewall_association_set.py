"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkFirewallAssociationSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_firewall_association

NetworkFirewallAssociationSet: TypeAlias = list[
    "capo_ec2.types.network_firewall_association.NetworkFirewallAssociation"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: NetworkFirewallAssociationSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.network_firewall_association

        capo_ec2.types.network_firewall_association.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(el: Element) -> NetworkFirewallAssociationSet:
    import capo_ec2.types.network_firewall_association

    out: NetworkFirewallAssociationSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_firewall_association.deserialize_ec2_query(child)
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkFirewallAssociationSet:
    import capo_ec2.types.network_firewall_association

    out: NetworkFirewallAssociationSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_firewall_association.deserialize_ec2_query(child)
        )
    return out
