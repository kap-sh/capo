"""Generated from Smithy shape ``com.amazonaws.sesv2#ImportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.failed_records_count
    import capo_sesv2.types.import_destination
    import capo_sesv2.types.job_id
    import capo_sesv2.types.job_status
    import capo_sesv2.types.processed_records_count
    import capo_sesv2.types.timestamp


class ImportJobSummary(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    import_destination: NotRequired[
        "capo_sesv2.types.import_destination.ImportDestination"
    ]
    job_status: NotRequired["capo_sesv2.types.job_status.JobStatus"]
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The date and time when the import job was created.</p>"""
    processed_records_count: NotRequired[
        "capo_sesv2.types.processed_records_count.ProcessedRecordsCount"
    ]
    """<p>The current number of records processed.</p>"""
    failed_records_count: NotRequired[
        "capo_sesv2.types.failed_records_count.FailedRecordsCount"
    ]
    """<p>The number of records that failed processing because of invalid input or other reasons.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportJobSummary:
    out: ImportJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("ImportDestination") is not None:
        import capo_sesv2.types.import_destination

        out["import_destination"] = (
            capo_sesv2.types.import_destination._deserialize_json(
                data["ImportDestination"]
            )
        )
    if data.get("JobStatus") is not None:
        import capo_sesv2.types.job_status

        out["job_status"] = capo_sesv2.types.job_status._deserialize_json(
            data["JobStatus"]
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["created_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("ProcessedRecordsCount") is not None:
        out["processed_records_count"] = data["ProcessedRecordsCount"]
    if data.get("FailedRecordsCount") is not None:
        out["failed_records_count"] = data["FailedRecordsCount"]
    return out
