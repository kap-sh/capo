"""Generated from Smithy shape ``com.amazonaws.guardduty#BucketPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.boolean


class BucketPolicy(TypedDict, closed=True):
    allows_public_read_access: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>A value that indicates whether public read access for the bucket is enabled through a bucket policy.</p>"""
    allows_public_write_access: NotRequired["capo_guardduty.types.boolean.Boolean"]
    """<p>A value that indicates whether public write access for the bucket is enabled through a bucket policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BucketPolicy:
    out: BucketPolicy = {}  # type: ignore[typeddict-item]
    if data.get("allowsPublicReadAccess") is not None:
        out["allows_public_read_access"] = data["allowsPublicReadAccess"]
    if data.get("allowsPublicWriteAccess") is not None:
        out["allows_public_write_access"] = data["allowsPublicWriteAccess"]
    return out
