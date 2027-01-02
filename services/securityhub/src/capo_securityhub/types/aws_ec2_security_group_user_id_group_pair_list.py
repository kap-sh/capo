"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2SecurityGroupUserIdGroupPairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ec2_security_group_user_id_group_pair

AwsEc2SecurityGroupUserIdGroupPairList: TypeAlias = list[
    "capo_securityhub.types.aws_ec2_security_group_user_id_group_pair.AwsEc2SecurityGroupUserIdGroupPair"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEc2SecurityGroupUserIdGroupPairList) -> list:
    import capo_securityhub.types.aws_ec2_security_group_user_id_group_pair

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ec2_security_group_user_id_group_pair._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEc2SecurityGroupUserIdGroupPairList:
    import capo_securityhub.types.aws_ec2_security_group_user_id_group_pair

    out: AwsEc2SecurityGroupUserIdGroupPairList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ec2_security_group_user_id_group_pair._deserialize_json(
                item
            )
        )
    return out
