"""Generated from Smithy shape ``com.amazonaws.macie2#BucketLevelPermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.access_control_list
    import capo_macie2.types.block_public_access
    import capo_macie2.types.bucket_policy


class BucketLevelPermissions(TypedDict, closed=True):
    access_control_list: NotRequired[
        "capo_macie2.types.access_control_list.AccessControlList"
    ]
    """<p>The permissions settings of the access control list (ACL) for the bucket. This value is null if an ACL hasn't been defined for the bucket.</p>"""
    block_public_access: NotRequired[
        "capo_macie2.types.block_public_access.BlockPublicAccess"
    ]
    """<p>The block public access settings for the bucket.</p>"""
    bucket_policy: NotRequired["capo_macie2.types.bucket_policy.BucketPolicy"]
    """<p>The permissions settings of the bucket policy for the bucket. This value is null if a bucket policy hasn't been defined for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketLevelPermissions:
    out: BucketLevelPermissions = {}  # type: ignore[typeddict-item]
    if data.get("accessControlList") is not None:
        import capo_macie2.types.access_control_list

        out["access_control_list"] = (
            capo_macie2.types.access_control_list._deserialize_json(
                data["accessControlList"]
            )
        )
    if data.get("blockPublicAccess") is not None:
        import capo_macie2.types.block_public_access

        out["block_public_access"] = (
            capo_macie2.types.block_public_access._deserialize_json(
                data["blockPublicAccess"]
            )
        )
    if data.get("bucketPolicy") is not None:
        import capo_macie2.types.bucket_policy

        out["bucket_policy"] = capo_macie2.types.bucket_policy._deserialize_json(
            data["bucketPolicy"]
        )
    return out
