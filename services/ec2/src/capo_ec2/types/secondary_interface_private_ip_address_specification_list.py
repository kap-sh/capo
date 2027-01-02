"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryInterfacePrivateIpAddressSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_interface_private_ip_address_specification

SecondaryInterfacePrivateIpAddressSpecificationList: TypeAlias = list[
    "capo_ec2.types.secondary_interface_private_ip_address_specification.SecondaryInterfacePrivateIpAddressSpecification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> SecondaryInterfacePrivateIpAddressSpecificationList:
    import capo_ec2.types.secondary_interface_private_ip_address_specification

    out: SecondaryInterfacePrivateIpAddressSpecificationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.secondary_interface_private_ip_address_specification._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> SecondaryInterfacePrivateIpAddressSpecificationList:
    import capo_ec2.types.secondary_interface_private_ip_address_specification

    out: SecondaryInterfacePrivateIpAddressSpecificationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.secondary_interface_private_ip_address_specification._deserialize_ec2_query(
                child
            )
        )
    return out
