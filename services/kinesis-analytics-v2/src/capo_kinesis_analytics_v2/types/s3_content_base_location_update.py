"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#S3ContentBaseLocationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.base_path
    import capo_kinesis_analytics_v2.types.bucket_arn


class S3ContentBaseLocationUpdate(TypedDict, closed=True):
    bucket_arn_update: NotRequired[
        "capo_kinesis_analytics_v2.types.bucket_arn.BucketARN"
    ]
    """<p>The updated Amazon Resource Name (ARN) of the S3 bucket.</p>"""
    base_path_update: NotRequired["capo_kinesis_analytics_v2.types.base_path.BasePath"]
    """<p>The updated S3 bucket path.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3ContentBaseLocationUpdate) -> dict:
    out: dict = {}
    if "bucket_arn_update" in value:
        out["BucketARNUpdate"] = value["bucket_arn_update"]
    if "base_path_update" in value:
        out["BasePathUpdate"] = value["base_path_update"]
    return out
