"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketBucketLifecycleConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list


class AwsS3BucketBucketLifecycleConfigurationDetails(TypedDict, closed=True):
    rules: NotRequired[
        "capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list.AwsS3BucketBucketLifecycleConfigurationRulesList"
    ]
    """<p>The lifecycle rules.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketBucketLifecycleConfigurationDetails) -> dict:
    out: dict = {}
    if "rules" in value:
        import capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list

        out["Rules"] = (
            capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list._serialize_json(
                value["rules"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsS3BucketBucketLifecycleConfigurationDetails:
    out: AwsS3BucketBucketLifecycleConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list

        out["rules"] = (
            capo_securityhub.types.aws_s3_bucket_bucket_lifecycle_configuration_rules_list._deserialize_json(
                data["Rules"]
            )
        )
    return out
