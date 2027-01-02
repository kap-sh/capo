"""Generated from Smithy shape ``com.amazonaws.ec2#ServiceLinkVirtualInterfaceSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.service_link_virtual_interface

ServiceLinkVirtualInterfaceSet: TypeAlias = list[
    "capo_ec2.types.service_link_virtual_interface.ServiceLinkVirtualInterface"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ServiceLinkVirtualInterfaceSet:
    import capo_ec2.types.service_link_virtual_interface

    out: ServiceLinkVirtualInterfaceSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.service_link_virtual_interface._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ServiceLinkVirtualInterfaceSet:
    import capo_ec2.types.service_link_virtual_interface

    out: ServiceLinkVirtualInterfaceSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.service_link_virtual_interface._deserialize_ec2_query(child)
        )
    return out
