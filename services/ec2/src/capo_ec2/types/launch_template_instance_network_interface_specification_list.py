"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceNetworkInterfaceSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_instance_network_interface_specification

LaunchTemplateInstanceNetworkInterfaceSpecificationList: TypeAlias = list[
    "capo_ec2.types.launch_template_instance_network_interface_specification.LaunchTemplateInstanceNetworkInterfaceSpecification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> LaunchTemplateInstanceNetworkInterfaceSpecificationList:
    import capo_ec2.types.launch_template_instance_network_interface_specification

    out: LaunchTemplateInstanceNetworkInterfaceSpecificationList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_instance_network_interface_specification._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> LaunchTemplateInstanceNetworkInterfaceSpecificationList:
    import capo_ec2.types.launch_template_instance_network_interface_specification

    out: LaunchTemplateInstanceNetworkInterfaceSpecificationList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_instance_network_interface_specification._deserialize_ec2_query(
                child
            )
        )
    return out
