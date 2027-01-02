"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#CancelImportTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.import_id
    import capo_cloudwatch_logs.types.import_statistics
    import capo_cloudwatch_logs.types.import_status
    import capo_cloudwatch_logs.types.timestamp


class CancelImportTaskResponse(TypedDict, closed=True):
    import_id: NotRequired["capo_cloudwatch_logs.types.import_id.ImportId"]
    """<p>The ID of the cancelled import task.</p>"""
    import_statistics: NotRequired[
        "capo_cloudwatch_logs.types.import_statistics.ImportStatistics"
    ]
    """<p>Statistics about the import progress at the time of cancellation.</p>"""
    import_status: NotRequired["capo_cloudwatch_logs.types.import_status.ImportStatus"]
    """<p>The final status of the import task. This will be set to CANCELLED.</p>"""
    creation_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the import task was created, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""
    last_updated_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp when the import task was cancelled, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelImportTaskResponse:
    out: CancelImportTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("importId") is not None:
        out["import_id"] = data["importId"]
    if data.get("importStatistics") is not None:
        import capo_cloudwatch_logs.types.import_statistics

        out["import_statistics"] = (
            capo_cloudwatch_logs.types.import_statistics._deserialize_aws_json_1_1(
                data["importStatistics"]
            )
        )
    if data.get("importStatus") is not None:
        import capo_cloudwatch_logs.types.import_status

        out["import_status"] = (
            capo_cloudwatch_logs.types.import_status._deserialize_aws_json_1_1(
                data["importStatus"]
            )
        )
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("lastUpdatedTime") is not None:
        out["last_updated_time"] = data["lastUpdatedTime"]
    return out
