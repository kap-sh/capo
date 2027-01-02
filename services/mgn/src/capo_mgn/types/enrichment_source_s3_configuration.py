"""Generated from Smithy shape ``com.amazonaws.mgn#EnrichmentSourceS3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.s3_bucket_name
    import capo_mgn.types.s3_key_name


class EnrichmentSourceS3Configuration(TypedDict, closed=True):
    s3_bucket: "capo_mgn.types.s3_bucket_name.S3BucketName"
    """<p>The name of the S3 bucket containing the source import file.</p>"""
    s3_bucket_owner: "capo_mgn.types.account_id.AccountID"
    """<p>The AWS account ID of the S3 bucket owner.</p>"""
    s3_key: "capo_mgn.types.s3_key_name.S3KeyName"
    """<p>The S3 key (path) for the source import file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EnrichmentSourceS3Configuration) -> dict:
    out: dict = {}
    out["s3Bucket"] = value["s3_bucket"]
    out["s3BucketOwner"] = value["s3_bucket_owner"]
    out["s3Key"] = value["s3_key"]
    return out
