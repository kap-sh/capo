"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketWebsiteConfigurationRoutingRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule

AwsS3BucketWebsiteConfigurationRoutingRules: TypeAlias = list[
    "capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule.AwsS3BucketWebsiteConfigurationRoutingRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketWebsiteConfigurationRoutingRules) -> list:
    import capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsS3BucketWebsiteConfigurationRoutingRules:
    import capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule

    out: AwsS3BucketWebsiteConfigurationRoutingRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_s3_bucket_website_configuration_routing_rule._deserialize_json(
                item
            )
        )
    return out
