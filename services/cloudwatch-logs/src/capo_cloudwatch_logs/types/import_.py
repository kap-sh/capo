"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#Import``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.arn
    import capo_cloudwatch_logs.types.error_message
    import capo_cloudwatch_logs.types.import_filter
    import capo_cloudwatch_logs.types.import_id
    import capo_cloudwatch_logs.types.import_statistics
    import capo_cloudwatch_logs.types.import_status
    import capo_cloudwatch_logs.types.timestamp


class Import(TypedDict, closed=True):
    import_id: NotRequired["capo_cloudwatch_logs.types.import_id.ImportId"]
    """<p>The unique identifier of the import task.</p>"""
    import_source_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the CloudTrail Lake Event Data Store being imported from.</p>"""
    import_status: NotRequired["capo_cloudwatch_logs.types.import_status.ImportStatus"]
    """<p>The current status of the import task. Valid values are IN_PROGRESS, CANCELLED, COMPLETED and FAILED.</p>"""
    import_destination_arn: NotRequired["capo_cloudwatch_logs.types.arn.Arn"]
    """<p>The ARN of the managed CloudWatch Logs log group where the events are being imported to.</p>"""
    import_statistics: NotRequired[
        "capo_cloudwatch_logs.types.import_statistics.ImportStatistics"
    ]
    """<p>Statistics about the import progress</p>"""
    import_filter: NotRequired["capo_cloudwatch_logs.types.import_filter.ImportFilter"]
    """<p>The filter criteria used for this import task.</p>"""
    creation_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""
    last_updated_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the import task was last updated, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""
    error_message: NotRequired["capo_cloudwatch_logs.types.error_message.ErrorMessage"]
    """<p>Error message related to any failed imports</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Import:
    out: Import = {}  # type: ignore[typeddict-item]
    if data.get("importId") is not None:
        out["import_id"] = data["importId"]
    if data.get("importSourceArn") is not None:
        out["import_source_arn"] = data["importSourceArn"]
    if data.get("importStatus") is not None:
        import capo_cloudwatch_logs.types.import_status

        out["import_status"] = (
            capo_cloudwatch_logs.types.import_status._deserialize_aws_json_1_1(
                data["importStatus"]
            )
        )
    if data.get("importDestinationArn") is not None:
        out["import_destination_arn"] = data["importDestinationArn"]
    if data.get("importStatistics") is not None:
        import capo_cloudwatch_logs.types.import_statistics

        out["import_statistics"] = (
            capo_cloudwatch_logs.types.import_statistics._deserialize_aws_json_1_1(
                data["importStatistics"]
            )
        )
    if data.get("importFilter") is not None:
        import capo_cloudwatch_logs.types.import_filter

        out["import_filter"] = (
            capo_cloudwatch_logs.types.import_filter._deserialize_aws_json_1_1(
                data["importFilter"]
            )
        )
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
