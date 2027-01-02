"""Generated from Smithy shape ``com.amazonaws.mgn#S3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.s3_bucket_name
    import capo_mgn.types.s3_key_name


class S3Configuration(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_mgn.types.s3_bucket_name.S3BucketName"]
    """<p>The name of the S3 bucket.</p>"""
    s3_bucket_owner: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>The AWS account ID of the S3 bucket owner.</p>"""
    s3_key: NotRequired["capo_mgn.types.s3_key_name.S3KeyName"]
    """<p>The S3 key (path) for the object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> S3Configuration:
    out: S3Configuration = {}  # type: ignore[typeddict-item]
    if data.get("s3Bucket") is not None:
        out["s3_bucket"] = data["s3Bucket"]
    if data.get("s3BucketOwner") is not None:
        out["s3_bucket_owner"] = data["s3BucketOwner"]
    if data.get("s3Key") is not None:
        out["s3_key"] = data["s3Key"]
    return out
