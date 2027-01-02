"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails(
    TypedDict, closed=True
):
    key: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The tag key.</p>"""
    value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The tag value</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails,
) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails:
    out: AwsS3BucketBucketLifecycleConfigurationRulesFilterPredicateTagDetails = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
