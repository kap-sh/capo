"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfaceIpv4AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_interface_ipv4_address

SecondaryInterfaceIpv4AddressList: TypeAlias = list[
    "capo_ec2.types.secondary_interface_ipv4_address.SecondaryInterfaceIpv4Address"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SecondaryInterfaceIpv4AddressList:
    import capo_ec2.types.secondary_interface_ipv4_address

    out: SecondaryInterfaceIpv4AddressList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.secondary_interface_ipv4_address._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> SecondaryInterfaceIpv4AddressList:
    import capo_ec2.types.secondary_interface_ipv4_address

    out: SecondaryInterfaceIpv4AddressList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.secondary_interface_ipv4_address._deserialize_ec2_query(
                child
            )
        )
    return out
