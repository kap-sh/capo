"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateSecondaryInterfaceIpv6AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

LaunchTemplateSecondaryInterfaceIpv6AddressList: TypeAlias = list[
    "capo_ec2.types.launch_template_secondary_interface_ipv6_address.LaunchTemplateSecondaryInterfaceIpv6Address"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: LaunchTemplateSecondaryInterfaceIpv6AddressList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.launch_template_secondary_interface_ipv6_address

        capo_ec2.types.launch_template_secondary_interface_ipv6_address.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def deserialize_ec2_query(
    el: Element,
) -> LaunchTemplateSecondaryInterfaceIpv6AddressList:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

    out: LaunchTemplateSecondaryInterfaceIpv6AddressList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_secondary_interface_ipv6_address.deserialize_ec2_query(
                child
            )
        )
    return out


def deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> LaunchTemplateSecondaryInterfaceIpv6AddressList:
    import capo_ec2.types.launch_template_secondary_interface_ipv6_address

    out: LaunchTemplateSecondaryInterfaceIpv6AddressList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_secondary_interface_ipv6_address.deserialize_ec2_query(
                child
            )
        )
    return out
