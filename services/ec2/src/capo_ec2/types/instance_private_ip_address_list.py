"""Generated from Smithy shape ``com.amazonaws.ec2#InstancePrivateIpAddressList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_private_ip_address

InstancePrivateIpAddressList: TypeAlias = list[
    "capo_ec2.types.instance_private_ip_address.InstancePrivateIpAddress"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstancePrivateIpAddressList:
    import capo_ec2.types.instance_private_ip_address

    out: InstancePrivateIpAddressList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.instance_private_ip_address._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstancePrivateIpAddressList:
    import capo_ec2.types.instance_private_ip_address

    out: InstancePrivateIpAddressList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.instance_private_ip_address._deserialize_ec2_query(child)
        )
    return out
