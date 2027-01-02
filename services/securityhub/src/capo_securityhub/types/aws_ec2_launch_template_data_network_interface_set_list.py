"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataNetworkInterfaceSetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details

AwsEc2LaunchTemplateDataNetworkInterfaceSetList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details.AwsEc2LaunchTemplateDataNetworkInterfaceSetDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2LaunchTemplateDataNetworkInterfaceSetList) -> list:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEc2LaunchTemplateDataNetworkInterfaceSetList:
    import capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details

    out: AwsEc2LaunchTemplateDataNetworkInterfaceSetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_launch_template_data_network_interface_set_details._deserialize_json(
                item
            )
        )
    return out
