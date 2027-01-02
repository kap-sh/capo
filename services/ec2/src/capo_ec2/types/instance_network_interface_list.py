"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceNetworkInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_network_interface

InstanceNetworkInterfaceList: TypeAlias = list[
    "capo_ec2.types.instance_network_interface.InstanceNetworkInterface"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceNetworkInterfaceList:
    import capo_ec2.types.instance_network_interface

    out: InstanceNetworkInterfaceList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.instance_network_interface._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstanceNetworkInterfaceList:
    import capo_ec2.types.instance_network_interface

    out: InstanceNetworkInterfaceList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.instance_network_interface._deserialize_ec2_query(child)
        )
    return out
