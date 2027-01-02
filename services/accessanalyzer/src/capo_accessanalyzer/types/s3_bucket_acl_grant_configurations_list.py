"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#S3BucketAclGrantConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.s3_bucket_acl_grant_configuration

S3BucketAclGrantConfigurationsList: TypeAlias = list[
    "capo_accessanalyzer.types.s3_bucket_acl_grant_configuration.S3BucketAclGrantConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: S3BucketAclGrantConfigurationsList) -> list:
    import capo_accessanalyzer.types.s3_bucket_acl_grant_configuration

    out: list = []
    for item in value:
        out.append(
            capo_accessanalyzer.types.s3_bucket_acl_grant_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> S3BucketAclGrantConfigurationsList:
    import capo_accessanalyzer.types.s3_bucket_acl_grant_configuration

    out: S3BucketAclGrantConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.s3_bucket_acl_grant_configuration._deserialize_json(
                item
            )
        )
    return out
