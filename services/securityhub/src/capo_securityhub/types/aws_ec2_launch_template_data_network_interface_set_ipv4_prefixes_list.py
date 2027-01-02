"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details

AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details.AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesList,
) -> list:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesList:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details

    out: AwsEc2LaunchTemplateDataNetworkInterfaceSetIpv4PrefixesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_ipv4_prefixes_details._deserialize_json(
                item
            )
        )
    return out
