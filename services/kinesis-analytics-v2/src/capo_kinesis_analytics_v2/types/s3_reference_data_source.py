"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#S3ReferenceDataSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.bucket_arn
    import capo_kinesis_analytics_v2.types.file_key


class S3ReferenceDataSource(TypedDict, closed=True):
    bucket_arn: NotRequired["capo_kinesis_analytics_v2.types.bucket_arn.BucketARN"]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket.</p>"""
    file_key: NotRequired["capo_kinesis_analytics_v2.types.file_key.FileKey"]
    """<p>The object key name containing the reference data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3ReferenceDataSource) -> dict:
    out: dict = {}
    if "bucket_arn" in value:
        out["BucketARN"] = value["bucket_arn"]
    if "file_key" in value:
        out["FileKey"] = value["file_key"]
    return out
