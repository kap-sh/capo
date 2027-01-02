"""Generated from Smithy shape ``com.amazonaws.guardduty#BucketLevelPermissions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.access_control_list
    import capo_guardduty.types.block_public_access
    import capo_guardduty.types.bucket_policy


class BucketLevelPermissions(TypedDict, closed=True):
    access_control_list: NotRequired[
        "capo_guardduty.types.access_control_list.AccessControlList"
    ]
    """<p>Contains information on how Access Control Policies are applied to the bucket.</p>"""
    bucket_policy: NotRequired["capo_guardduty.types.bucket_policy.BucketPolicy"]
    """<p>Contains information on the bucket policies for the S3 bucket.</p>"""
    block_public_access: NotRequired[
        "capo_guardduty.types.block_public_access.BlockPublicAccess"
    ]
    """<p>Contains information on which account level S3 Block Public Access settings are applied to the S3 bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketLevelPermissions:
    out: BucketLevelPermissions = {}  # type: ignore[typeddict-item]
    if data.get("accessControlList") is not None:
        import capo_guardduty.types.access_control_list

        out["access_control_list"] = (
            capo_guardduty.types.access_control_list._deserialize_json(
                data["accessControlList"]
            )
        )
    if data.get("bucketPolicy") is not None:
        import capo_guardduty.types.bucket_policy

        out["bucket_policy"] = capo_guardduty.types.bucket_policy._deserialize_json(
            data["bucketPolicy"]
        )
    if data.get("blockPublicAccess") is not None:
        import capo_guardduty.types.block_public_access

        out["block_public_access"] = (
            capo_guardduty.types.block_public_access._deserialize_json(
                data["blockPublicAccess"]
            )
        )
    return out
