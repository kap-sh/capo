"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#S3Configuration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.bucket_arn
    import capo_kinesis_analytics.types.file_key
    import capo_kinesis_analytics.types.role_arn


class S3Configuration(TypedDict, closed=True):
    role_arn: "capo_kinesis_analytics.types.role_arn.RoleARN"
    """<p>IAM ARN of the role used to access the data.</p>"""
    bucket_arn: "capo_kinesis_analytics.types.bucket_arn.BucketARN"
    """<p>ARN of the S3 bucket that contains the data.</p>"""
    file_key: "capo_kinesis_analytics.types.file_key.FileKey"
    """<p>The name of the object that contains the data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3Configuration) -> dict:
    out: dict = {}
    out["RoleARN"] = value["role_arn"]
    out["BucketARN"] = value["bucket_arn"]
    out["FileKey"] = value["file_key"]
    return out
