"""Generated from Smithy shape ``com.amazonaws.timestreamquery#S3ReportLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.s3_bucket_name
    import capo_timestream_query.types.s3_object_key


class S3ReportLocation(TypedDict, closed=True):
    bucket_name: NotRequired["capo_timestream_query.types.s3_bucket_name.S3BucketName"]
    """<p> S3 bucket name. </p>"""
    object_key: NotRequired["capo_timestream_query.types.s3_object_key.S3ObjectKey"]
    """<p>S3 key. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> S3ReportLocation:
    out: S3ReportLocation = {}  # type: ignore[typeddict-item]
    if data.get("BucketName") is not None:
        out["bucket_name"] = data["BucketName"]
    if data.get("ObjectKey") is not None:
        out["object_key"] = data["ObjectKey"]
    return out
