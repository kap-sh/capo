"""Generated from Smithy shape ``com.amazonaws.pinpoint#ExportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__integer
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.export_job_resource
    import capo_pinpoint.types.job_status
    import capo_pinpoint.types.list_of__string


class ExportJobResponse(TypedDict, closed=True):
    application_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the application that's associated with the export job.</p>"""
    completed_pieces: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The number of pieces that were processed successfully (completed) by the export job, as of the time of the request.</p>"""
    completion_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the export job was completed.</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the export job was created.</p>"""
    definition: NotRequired["capo_pinpoint.types.export_job_resource.ExportJobResource"]
    """<p>The resource settings that apply to the export job.</p>"""
    failed_pieces: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The number of pieces that weren't processed successfully (failed) by the export job, as of the time of the request.</p>"""
    failures: NotRequired["capo_pinpoint.types.list_of__string.ListOf__string"]
    """<p>An array of entries, one for each of the first 100 entries that weren't processed successfully (failed) by the export job, if any.</p>"""
    id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the export job.</p>"""
    job_status: NotRequired["capo_pinpoint.types.job_status.JobStatus"]
    """<p>The status of the export job. The job status is FAILED if Amazon Pinpoint wasn't able to process one or more pieces in the job.</p>"""
    total_failures: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The total number of endpoint definitions that weren't processed successfully (failed) by the export job, typically because an error, such as a syntax error, occurred.</p>"""
    total_pieces: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The total number of pieces that must be processed to complete the export job. Each piece consists of an approximately equal portion of the endpoint definitions that are part of the export job.</p>"""
    total_processed: NotRequired["capo_pinpoint.types.__integer.__integer"]
    """<p>The total number of endpoint definitions that were processed by the export job.</p>"""
    type: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The job type. This value is EXPORT for export jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportJobResponse:
    out: ExportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("CompletedPieces") is not None:
        out["completed_pieces"] = data["CompletedPieces"]
    if data.get("CompletionDate") is not None:
        out["completion_date"] = data["CompletionDate"]
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("Definition") is not None:
        import capo_pinpoint.types.export_job_resource

        out["definition"] = capo_pinpoint.types.export_job_resource._deserialize_json(
            data["Definition"]
        )
    if data.get("FailedPieces") is not None:
        out["failed_pieces"] = data["FailedPieces"]
    if data.get("Failures") is not None:
        import capo_pinpoint.types.list_of__string

        out["failures"] = capo_pinpoint.types.list_of__string._deserialize_json(
            data["Failures"]
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("JobStatus") is not None:
        import capo_pinpoint.types.job_status

        out["job_status"] = capo_pinpoint.types.job_status._deserialize_json(
            data["JobStatus"]
        )
    if data.get("TotalFailures") is not None:
        out["total_failures"] = data["TotalFailures"]
    if data.get("TotalPieces") is not None:
        out["total_pieces"] = data["TotalPieces"]
    if data.get("TotalProcessed") is not None:
        out["total_processed"] = data["TotalProcessed"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
