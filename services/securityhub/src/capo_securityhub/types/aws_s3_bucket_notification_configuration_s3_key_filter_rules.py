"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketNotificationConfigurationS3KeyFilterRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule

AwsS3BucketNotificationConfigurationS3KeyFilterRules: TypeAlias = list[
    "capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule.AwsS3BucketNotificationConfigurationS3KeyFilterRule"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsS3BucketNotificationConfigurationS3KeyFilterRules,
) -> list:
    import capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> AwsS3BucketNotificationConfigurationS3KeyFilterRules:
    import capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule

    out: AwsS3BucketNotificationConfigurationS3KeyFilterRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_s3_bucket_notification_configuration_s3_key_filter_rule._deserialize_json(
                item
            )
        )
    return out
