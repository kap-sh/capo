"""Generated from Smithy shape ``com.amazonaws.sesv2#GetImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.failed_records_count
    import capo_sesv2.types.failure_info
    import capo_sesv2.types.import_data_source
    import capo_sesv2.types.import_destination
    import capo_sesv2.types.job_id
    import capo_sesv2.types.job_status
    import capo_sesv2.types.processed_records_count
    import capo_sesv2.types.timestamp


class GetImportJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    """<p>A string that represents the import job ID.</p>"""
    import_destination: NotRequired[
        "capo_sesv2.types.import_destination.ImportDestination"
    ]
    """<p>The destination of the import job.</p>"""
    import_data_source: NotRequired[
        "capo_sesv2.types.import_data_source.ImportDataSource"
    ]
    """<p>The data source of the import job.</p>"""
    failure_info: NotRequired["capo_sesv2.types.failure_info.FailureInfo"]
    """<p>The failure details about an import job.</p>"""
    job_status: NotRequired["capo_sesv2.types.job_status.JobStatus"]
    """<p>The status of the import job.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time stamp of when the import job was created.</p>"""
    completed_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The time stamp of when the import job was completed.</p>"""
    processed_records_count: NotRequired[
        "capo_sesv2.types.processed_records_count.ProcessedRecordsCount"
    ]
    """<p>The current number of records processed.</p>"""
    failed_records_count: NotRequired[
        "capo_sesv2.types.failed_records_count.FailedRecordsCount"
    ]
    """<p>The number of records that failed processing because of invalid input or other reasons.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportJobResponse:
    out: GetImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("ImportDestination") is not None:
        import capo_sesv2.types.import_destination

        out["import_destination"] = (
            capo_sesv2.types.import_destination._deserialize_json(
                data["ImportDestination"]
            )
        )
    if data.get("ImportDataSource") is not None:
        import capo_sesv2.types.import_data_source

        out["import_data_source"] = (
            capo_sesv2.types.import_data_source._deserialize_json(
                data["ImportDataSource"]
            )
        )
    if data.get("FailureInfo") is not None:
        import capo_sesv2.types.failure_info

        out["failure_info"] = capo_sesv2.types.failure_info._deserialize_json(
            data["FailureInfo"]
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
    if data.get("CompletedTimestamp") is not None:
        import capo_sesv2.types.timestamp

        out["completed_timestamp"] = capo_sesv2.types.timestamp._deserialize_json(
            data["CompletedTimestamp"]
        )
    if data.get("ProcessedRecordsCount") is not None:
        out["processed_records_count"] = data["ProcessedRecordsCount"]
    if data.get("FailedRecordsCount") is not None:
        out["failed_records_count"] = data["FailedRecordsCount"]
    return out
