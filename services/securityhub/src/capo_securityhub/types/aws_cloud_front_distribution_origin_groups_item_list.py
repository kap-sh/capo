"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionOriginGroupsItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_cloud_front_distribution_origin_group

AwsCloudFrontDistributionOriginGroupsItemList: TypeAlias = list[
    "capo_securityhub.types.aws_cloud_front_distribution_origin_group.AwsCloudFrontDistributionOriginGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFrontDistributionOriginGroupsItemList) -> list:
    import capo_securityhub.types.aws_cloud_front_distribution_origin_group

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_cloud_front_distribution_origin_group._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsCloudFrontDistributionOriginGroupsItemList:
    import capo_securityhub.types.aws_cloud_front_distribution_origin_group

    out: AwsCloudFrontDistributionOriginGroupsItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_cloud_front_distribution_origin_group._deserialize_json(
                item
            )
        )
    return out
