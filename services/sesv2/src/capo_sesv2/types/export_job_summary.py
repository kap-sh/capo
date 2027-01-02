"""Generated from Smithy shape ``com.amazonaws.sesv2#ExportJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.export_source_type
    import capo_sesv2.types.job_id
    import capo_sesv2.types.job_status
    import capo_sesv2.types.timestamp


class ExportJobSummary(TypedDict, closed=True):
    job_id: NotRequired["capo_sesv2.types.job_id.JobId"]
    """<p>The export job ID.</p>"""
    export_source_type: NotRequired[
        "capo_sesv2.types.export_source_type.ExportSourceType"
    ]
    """<p>The source type of the export job.</p>"""
    job_status: NotRequired["capo_sesv2.types.job_status.JobStatus"]
    """<p>The status of the export job.</p>"""
    created_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The timestamp of when the export job was created.</p>"""
    completed_timestamp: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The timestamp of when the export job was completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportJobSummary:
    out: ExportJobSummary = {}  # type: ignore[typeddict-item]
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
    return out
