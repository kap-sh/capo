"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceNetworkInterfaceSpecificationRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_instance_network_interface_specification_request

LaunchTemplateInstanceNetworkInterfaceSpecificationRequestList: TypeAlias = list[
    "capo_ec2.types.launch_template_instance_network_interface_specification_request.LaunchTemplateInstanceNetworkInterfaceSpecificationRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateInstanceNetworkInterfaceSpecificationRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.launch_template_instance_network_interface_specification_request

        capo_ec2.types.launch_template_instance_network_interface_specification_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
