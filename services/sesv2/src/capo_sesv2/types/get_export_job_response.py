"""Generated from Smithy shape ``com.amazonaws.sesv2#GetExportJobResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.export_data_source
    import capo_sesv2.types.export_destination
    import capo_sesv2.types.export_source_type
    import capo_sesv2.types.export_statistics
    import capo_sesv2.types.failure_info
    import capo_sesv2.types.job_id
    import capo_sesv2.types.job_status
    import capo_sesv2.types.timestamp


class GetExportJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    """<p>The export job ID.</p>"""
    export_source_type: NotRequired[
        "capo_sesv2.types.export_source_type.ExportSourceType"
    ]
    """<p>The type of source of the export job.</p>"""
    job_status: NotRequired["capo_sesv2.types.job_status.JobStatus"]
    """<p>The status of the export job.</p>"""
    export_destination: NotRequired[
        "capo_sesv2.types.export_destination.ExportDestination"
    ]
    """<p>The destination of the export job. When <code>JobStatus</code> is <code>COMPLETED</code>, this object includes <code>S3Url</code>, a pre-signed URL that you use to download the export file.</p>"""
    export_data_source: NotRequired[
        "capo_sesv2.types.export_data_source.ExportDataSource"
    ]
    """<p>The data source of the export job.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The timestamp of when the export job was created.</p>"""
    completed_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The timestamp of when the export job was completed.</p>"""
    failure_info: NotRequired["capo_sesv2.types.failure_info.FailureInfo"]
    """<p>The failure details about an export job.</p>"""
    statistics: NotRequired["capo_sesv2.types.export_statistics.ExportStatistics"]
    """<p>The statistics about the export job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetExportJobResponse:
    out: GetExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("ExportSourceType") is not None:
        import capo_sesv2.types.export_source_type

        out["export_source_type"] = (
            capo_sesv2.types.export_source_type._deserialize_json(
                data["ExportSourceType"]
            )
        )
    if data.get("JobStatus") is not None:
        import capo_sesv2.types.job_status

        out["job_status"] = capo_sesv2.types.job_status._deserialize_json(
            data["JobStatus"]
        )
    if data.get("ExportDestination") is not None:
        import capo_sesv2.types.export_destination

        out["export_destination"] = (
            capo_sesv2.types.export_destination._deserialize_json(
                data["ExportDestination"]
            )
        )
    if data.get("ExportDataSource") is not None:
        import capo_sesv2.types.export_data_source

        out["export_data_source"] = (
            capo_sesv2.types.export_data_source._deserialize_json(
                data["ExportDataSource"]
            )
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
    if data.get("FailureInfo") is not None:
        import capo_sesv2.types.failure_info

        out["failure_info"] = capo_sesv2.types.failure_info._deserialize_json(
            data["FailureInfo"]
        )
    if data.get("Statistics") is not None:
        import capo_sesv2.types.export_statistics

        out["statistics"] = capo_sesv2.types.export_statistics._deserialize_json(
            data["Statistics"]
        )
    return out


def _redact_sensitive(value: GetExportJobResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "export_data_source" in value:
        import capo_sesv2.types.export_data_source

        out["export_data_source"] = (
            capo_sesv2.types.export_data_source._redact_sensitive(
                value["export_data_source"]
            )
        )
    return out
