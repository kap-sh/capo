"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#S3ReferenceDataSourceUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.bucket_arn
    import capo_kinesis_analytics_v2.types.file_key


class S3ReferenceDataSourceUpdate(TypedDict, closed=True):
    bucket_arn_update: NotRequired[
        "capo_kinesis_analytics_v2.types.bucket_arn.BucketARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the S3 bucket.</p>"""
    file_key_update: NotRequired["capo_kinesis_analytics_v2.types.file_key.FileKey"]
    """<p>The object key name.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3ReferenceDataSourceUpdate) -> dict:
    out: dict = {}
    if "bucket_arn_update" in value:
        out["BucketARNUpdate"] = value["bucket_arn_update"]
    if "file_key_update" in value:
        out["FileKeyUpdate"] = value["file_key_update"]
    return out
