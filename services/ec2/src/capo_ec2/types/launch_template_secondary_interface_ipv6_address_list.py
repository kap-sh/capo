"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateSecondaryInterfaceIpv6AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

LaunchTemplateSecondaryInterfaceIpv6AddressList: TypeAlias = list[
    "capo_ec2.types.launch_template_secondary_interface_ipv6_address.LaunchTemplateSecondaryInterfaceIpv6Address"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> LaunchTemplateSecondaryInterfaceIpv6AddressList:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

    out: LaunchTemplateSecondaryInterfaceIpv6AddressList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_secondary_interface_ipv6_address._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> LaunchTemplateSecondaryInterfaceIpv6AddressList:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

    out: LaunchTemplateSecondaryInterfaceIpv6AddressList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_secondary_interface_ipv6_address._deserialize_ec2_query(
                child
            )
        )
    return out
