"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails(
    TypedDict, closed=True
):
    days: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of days that an object is noncurrent before Amazon S3 can perform the associated action.</p>"""
    storage_class: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The class of storage to change the object to after the object is noncurrent for the specified number of days.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails,
) -> dict:
    out: dict = {}
    if "days" in value:
        out["Days"] = value["days"]
    if "storage_class" in value:
        out["StorageClass"] = value["storage_class"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails:
    out: AwsS3BucketBucketLifecycleConfigurationRulesNoncurrentVersionTransitionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Days") is not None:
        out["days"] = data["Days"]
    if data.get("StorageClass") is not None:
        out["storage_class"] = data["StorageClass"]
    return out
