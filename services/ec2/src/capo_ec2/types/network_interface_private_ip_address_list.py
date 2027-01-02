"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInterfacePrivateIpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_private_ip_address

NetworkInterfacePrivateIpAddressList: TypeAlias = list[
    "capo_ec2.types.network_interface_private_ip_address.NetworkInterfacePrivateIpAddress"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInterfacePrivateIpAddressList:
    import capo_ec2.types.network_interface_private_ip_address

    out: NetworkInterfacePrivateIpAddressList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_interface_private_ip_address._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkInterfacePrivateIpAddressList:
    import capo_ec2.types.network_interface_private_ip_address

    out: NetworkInterfacePrivateIpAddressList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_interface_private_ip_address._deserialize_ec2_query(
                child
            )
        )
    return out
