"""Generated from Smithy shape ``com.amazonaws.guardduty#PublicAccessConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.public_access_status
    import capo_guardduty.types.public_acl_ignore_behavior
    import capo_guardduty.types.public_bucket_restrict_behavior


class PublicAccessConfiguration(TypedDict, closed=True):
    public_acl_access: NotRequired[
        "capo_guardduty.types.public_access_status.PublicAccessStatus"
    ]
    """<p>Indicates whether or not there is a setting that allows public access to the Amazon S3 buckets through access control lists (ACLs).</p>"""
    public_policy_access: NotRequired[
        "capo_guardduty.types.public_access_status.PublicAccessStatus"
    ]
    """<p>Indicates whether or not there is a setting that allows public access to the Amazon S3 bucket policy.</p>"""
    public_acl_ignore_behavior: NotRequired[
        "capo_guardduty.types.public_acl_ignore_behavior.PublicAclIgnoreBehavior"
    ]
    """<p>Indicates whether or not there is a setting that ignores all public access control lists (ACLs) on the Amazon S3 bucket and the objects that it contains.</p>"""
    public_bucket_restrict_behavior: NotRequired[
        "capo_guardduty.types.public_bucket_restrict_behavior.PublicBucketRestrictBehavior"
    ]
    """<p>Indicates whether or not there is a setting that restricts access to the bucket with specified policies.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PublicAccessConfiguration:
    out: PublicAccessConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("publicAclAccess") is not None:
        import capo_guardduty.types.public_access_status

        out["public_acl_access"] = (
            capo_guardduty.types.public_access_status._deserialize_json(
                data["publicAclAccess"]
            )
        )
    if data.get("publicPolicyAccess") is not None:
        import capo_guardduty.types.public_access_status

        out["public_policy_access"] = (
            capo_guardduty.types.public_access_status._deserialize_json(
                data["publicPolicyAccess"]
            )
        )
    if data.get("publicAclIgnoreBehavior") is not None:
        import capo_guardduty.types.public_acl_ignore_behavior

        out["public_acl_ignore_behavior"] = (
            capo_guardduty.types.public_acl_ignore_behavior._deserialize_json(
                data["publicAclIgnoreBehavior"]
            )
        )
    if data.get("publicBucketRestrictBehavior") is not None:
        import capo_guardduty.types.public_bucket_restrict_behavior

        out["public_bucket_restrict_behavior"] = (
            capo_guardduty.types.public_bucket_restrict_behavior._deserialize_json(
                data["publicBucketRestrictBehavior"]
            )
        )
    return out
