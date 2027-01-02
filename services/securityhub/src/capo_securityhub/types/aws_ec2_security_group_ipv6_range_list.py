"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2SecurityGroupIpv6RangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_security_group_ipv6_range

AwsEc2SecurityGroupIpv6RangeList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_security_group_ipv6_range.AwsEc2SecurityGroupIpv6Range"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2SecurityGroupIpv6RangeList) -> list:
    import capo_securityhub.types.aws_ec2_security_group_ipv6_range

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_security_group_ipv6_range._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEc2SecurityGroupIpv6RangeList:
    import capo_securityhub.types.aws_ec2_security_group_ipv6_range

    out: AwsEc2SecurityGroupIpv6RangeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_security_group_ipv6_range._deserialize_json(
                item
            )
        )
    return out
