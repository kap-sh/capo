"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2NetworkInterfaceIpV6AddressList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail

AwsEc2NetworkInterfaceIpV6AddressList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail.AwsEc2NetworkInterfaceIpV6AddressDetail"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2NetworkInterfaceIpV6AddressList) -> list:
    import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEc2NetworkInterfaceIpV6AddressList:
    import capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail

    out: AwsEc2NetworkInterfaceIpV6AddressList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_network_interface_ip_v6_address_detail._deserialize_json(
                item
            )
        )
    return out
