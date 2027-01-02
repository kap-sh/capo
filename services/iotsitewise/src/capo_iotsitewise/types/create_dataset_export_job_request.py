"""Generated from Smithy shape ``com.amazonaws.iotsitewise#CreateDatasetExportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.client_token
    import capo_iotsitewise.types.dataset_export_job_name_input
    import capo_iotsitewise.types.export_error_report_location
    import capo_iotsitewise.types.processing_input
    import capo_iotsitewise.types.s3_uri
    import capo_iotsitewise.types.workspace_name


class CreateDatasetExportJobRequest(TypedDict, closed=True):
    workspace_name: "capo_iotsitewise.types.workspace_name.WorkspaceName"
    """<p>The name of the workspace in which to create the dataset export job.</p>"""
    client_token: NotRequired["capo_iotsitewise.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. The AWS SDKs and CLI populate this automatically.</p>"""
    destination_s3_uri: "capo_iotsitewise.types.s3_uri.S3Uri"
    """<p>The S3 URI where output clips will be written.</p>"""
    input: "capo_iotsitewise.types.processing_input.ProcessingInput"
    """<p>The processing input source.</p>"""
    job_name: NotRequired[
        "capo_iotsitewise.types.dataset_export_job_name_input.DatasetExportJobNameInput"
    ]
    """<p>An optional name for the export job. When omitted, one will be created based on type of job and start time.</p>"""
    error_report_location: (
        "capo_iotsitewise.types.export_error_report_location.ExportErrorReportLocation"
    )
    """<p>The location where the error report will be written on failure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDatasetExportJobRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["destinationS3Uri"] = value["destination_s3_uri"]
    import capo_iotsitewise.types.processing_input

    out["input"] = capo_iotsitewise.types.processing_input._serialize_json(
        value["input"]
    )
    if "job_name" in value:
        out["jobName"] = value["job_name"]
    import capo_iotsitewise.types.export_error_report_location

    out["errorReportLocation"] = (
        capo_iotsitewise.types.export_error_report_location._serialize_json(
            value["error_report_location"]
        )
    )
    return out
