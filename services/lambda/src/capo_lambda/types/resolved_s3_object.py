"""Generated from Smithy shape ``com.amazonaws.lambda#ResolvedS3Object``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.s3_bucket
    import capo_lambda.types.s3_key
    import capo_lambda.types.s3_object_version


class ResolvedS3Object(TypedDict, closed=True):
    s3_bucket: NotRequired["capo_lambda.types.s3_bucket.S3Bucket"]
    """<p>The Amazon S3 bucket that contains the deployment package.</p>"""
    s3_key: NotRequired["capo_lambda.types.s3_key.S3Key"]
    """<p>The Amazon S3 key of the deployment package.</p>"""
    s3_object_version: NotRequired[
        "capo_lambda.types.s3_object_version.S3ObjectVersion"
    ]
    """<p>The version of the deployment package object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResolvedS3Object:
    out: ResolvedS3Object = {}  # type: ignore[typeddict-item]
    if data.get("S3Bucket") is not None:
        out["s3_bucket"] = data["S3Bucket"]
    if data.get("S3Key") is not None:
        out["s3_key"] = data["S3Key"]
    if data.get("S3ObjectVersion") is not None:
        out["s3_object_version"] = data["S3ObjectVersion"]
    return out
