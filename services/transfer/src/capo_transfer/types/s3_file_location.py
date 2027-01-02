"""Generated from Smithy shape ``com.amazonaws.transfer#S3FileLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.s3_bucket
    import capo_transfer.types.s3_etag
    import capo_transfer.types.s3_key
    import capo_transfer.types.s3_version_id


class S3FileLocation(TypedDict, closed=True):
    bucket: NotRequired["capo_transfer.types.s3_bucket.S3Bucket"]
    """<p>Specifies the S3 bucket that contains the file being used.</p>"""
    key: NotRequired["capo_transfer.types.s3_key.S3Key"]
    """<p>The name assigned to the file when it was created in Amazon S3. You use the object key to retrieve the object.</p>"""
    version_id: NotRequired["capo_transfer.types.s3_version_id.S3VersionId"]
    """<p>Specifies the file version.</p>"""
    etag: NotRequired["capo_transfer.types.s3_etag.S3Etag"]
    """<p>The entity tag is a hash of the object. The ETag reflects changes only to the contents of an object, not its metadata.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> S3FileLocation:
    out: S3FileLocation = {}  # type: ignore[typeddict-item]
    if data.get("Bucket") is not None:
        out["bucket"] = data["Bucket"]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("VersionId") is not None:
        out["version_id"] = data["VersionId"]
    if data.get("Etag") is not None:
        out["etag"] = data["Etag"]
    return out
