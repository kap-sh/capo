"""Generated from Smithy shape ``com.amazonaws.dynamodb#ImportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.cloud_watch_log_group_arn
    import capo_dynamodb.types.import_arn
    import capo_dynamodb.types.import_end_time
    import capo_dynamodb.types.import_start_time
    import capo_dynamodb.types.import_status
    import capo_dynamodb.types.input_format
    import capo_dynamodb.types.s3_bucket_source
    import capo_dynamodb.types.table_arn


class ImportSummary(TypedDict, closed=True):
    import_arn: NotRequired["capo_dynamodb.types.import_arn.ImportArn"]
    """<p> The Amazon Resource Number (ARN) corresponding to the import request. </p>"""
    import_status: NotRequired["capo_dynamodb.types.import_status.ImportStatus"]
    """<p> The status of the import operation. </p>"""
    table_arn: NotRequired["capo_dynamodb.types.table_arn.TableArn"]
    """<p> The Amazon Resource Number (ARN) of the table being imported into. </p>"""
    s3_bucket_source: NotRequired["capo_dynamodb.types.s3_bucket_source.S3BucketSource"]
    """<p> The path and S3 bucket of the source file that is being imported. This includes the S3Bucket (required), S3KeyPrefix (optional) and S3BucketOwner (optional if the bucket is owned by the requester). </p>"""
    cloud_watch_log_group_arn: NotRequired[
        "capo_dynamodb.types.cloud_watch_log_group_arn.CloudWatchLogGroupArn"
    ]
    """<p> The Amazon Resource Number (ARN) of the Cloudwatch Log Group associated with this import task. </p>"""
    input_format: NotRequired["capo_dynamodb.types.input_format.InputFormat"]
    """<p> The format of the source data. Valid values are <code>CSV</code>, <code>DYNAMODB_JSON</code> or <code>ION</code>.</p>"""
    start_time: NotRequired["capo_dynamodb.types.import_start_time.ImportStartTime"]
    """<p> The time at which this import task began. </p>"""
    end_time: NotRequired["capo_dynamodb.types.import_end_time.ImportEndTime"]
    """<p> The time at which this import task ended. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ImportSummary:
    out: ImportSummary = {}  # type: ignore[typeddict-item]
    if data.get("ImportArn") is not None:
        out["import_arn"] = data["ImportArn"]
    if data.get("ImportStatus") is not None:
        import capo_dynamodb.types.import_status

        out["import_status"] = (
            capo_dynamodb.types.import_status._deserialize_aws_json_1_0(
                data["ImportStatus"]
            )
        )
    if data.get("TableArn") is not None:
        out["table_arn"] = data["TableArn"]
    if data.get("S3BucketSource") is not None:
        import capo_dynamodb.types.s3_bucket_source

        out["s3_bucket_source"] = (
            capo_dynamodb.types.s3_bucket_source._deserialize_aws_json_1_0(
                data["S3BucketSource"]
            )
        )
    if data.get("CloudWatchLogGroupArn") is not None:
        out["cloud_watch_log_group_arn"] = data["CloudWatchLogGroupArn"]
    if data.get("InputFormat") is not None:
        import capo_dynamodb.types.input_format

        out["input_format"] = (
            capo_dynamodb.types.input_format._deserialize_aws_json_1_0(
                data["InputFormat"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_dynamodb.types.import_start_time

        out["start_time"] = (
            capo_dynamodb.types.import_start_time._deserialize_aws_json_1_0(
                data["StartTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_dynamodb.types.import_end_time

        out["end_time"] = capo_dynamodb.types.import_end_time._deserialize_aws_json_1_0(
            data["EndTime"]
        )
    return out
