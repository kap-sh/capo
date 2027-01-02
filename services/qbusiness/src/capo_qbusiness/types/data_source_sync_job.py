"""Generated from Smithy shape ``com.amazonaws.qbusiness#DataSourceSyncJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.data_source_sync_job_metrics
    import capo_qbusiness.types.data_source_sync_job_status
    import capo_qbusiness.types.error_detail
    import capo_qbusiness.types.execution_id
    import capo_qbusiness.types.string
    import capo_qbusiness.types.timestamp


class DataSourceSyncJob(TypedDict, closed=True):
    execution_id: NotRequired["capo_qbusiness.types.execution_id.ExecutionId"]
    """<p>The identifier of a data source synchronization job.</p>"""
    start_time: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix time stamp when the data source synchronization job started.</p>"""
    end_time: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the synchronization job completed.</p>"""
    status: NotRequired[
        "capo_qbusiness.types.data_source_sync_job_status.DataSourceSyncJobStatus"
    ]
    """<p>The status of the synchronization job. When the <code>Status</code> field is set to <code>SUCCEEDED</code>, the synchronization job is done. If the status code is <code>FAILED</code>, the <code>ErrorCode</code> and <code>ErrorMessage</code> fields give you the reason for the failure.</p>"""
    error: NotRequired["capo_qbusiness.types.error_detail.ErrorDetail"]
    """<p>If the <code>Status</code> field is set to <code>FAILED</code>, the <code>ErrorCode</code> field indicates the reason the synchronization failed. </p>"""
    data_source_error_code: NotRequired["capo_qbusiness.types.string.String"]
    """<p>If the reason that the synchronization failed is due to an error with the underlying data source, this field contains a code that identifies the error.</p>"""
    metrics: NotRequired[
        "capo_qbusiness.types.data_source_sync_job_metrics.DataSourceSyncJobMetrics"
    ]
    """<p>Maps a batch delete document request to a specific data source sync job. This is optional and should only be supplied when documents are deleted by a data source connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceSyncJob:
    out: DataSourceSyncJob = {}  # type: ignore[typeddict-item]
    if data.get("executionId") is not None:
        out["execution_id"] = data["executionId"]
    if data.get("startTime") is not None:
        import capo_qbusiness.types.timestamp

        out["start_time"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_qbusiness.types.timestamp

        out["end_time"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["endTime"]
        )
    if data.get("status") is not None:
        import capo_qbusiness.types.data_source_sync_job_status

        out["status"] = (
            capo_qbusiness.types.data_source_sync_job_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("error") is not None:
        import capo_qbusiness.types.error_detail

        out["error"] = capo_qbusiness.types.error_detail._deserialize_json(
            data["error"]
        )
    if data.get("dataSourceErrorCode") is not None:
        out["data_source_error_code"] = data["dataSourceErrorCode"]
    if data.get("metrics") is not None:
        import capo_qbusiness.types.data_source_sync_job_metrics

        out["metrics"] = (
            capo_qbusiness.types.data_source_sync_job_metrics._deserialize_json(
                data["metrics"]
            )
        )
    return out
