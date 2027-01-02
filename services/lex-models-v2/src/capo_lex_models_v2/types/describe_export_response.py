"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.export_resource_specification
    import capo_lex_models_v2.types.export_status
    import capo_lex_models_v2.types.failure_reasons
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.import_export_file_format
    import capo_lex_models_v2.types.presigned_s3_url
    import capo_lex_models_v2.types.timestamp


class DescribeExportResponse(TypedDict, closed=True):
    export_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the described export.</p>"""
    resource_specification: NotRequired[
        "capo_lex_models_v2.types.export_resource_specification.ExportResourceSpecification"
    ]
    """<p>The bot, bot ID, and optional locale ID of the exported bot or bot locale.</p>"""
    file_format: NotRequired[
        "capo_lex_models_v2.types.import_export_file_format.ImportExportFileFormat"
    ]
    """<p>The file format used in the files that describe the resource. </p>"""
    export_status: NotRequired["capo_lex_models_v2.types.export_status.ExportStatus"]
    """<p>The status of the export. When the status is <code>Complete</code> the export archive file is available for download.</p>"""
    failure_reasons: NotRequired[
        "capo_lex_models_v2.types.failure_reasons.FailureReasons"
    ]
    """<p>If the <code>exportStatus</code> is failed, contains one or more reasons why the export could not be completed.</p>"""
    download_url: NotRequired[
        "capo_lex_models_v2.types.presigned_s3_url.PresignedS3Url"
    ]
    """<p>A pre-signed S3 URL that points to the bot or bot locale archive. The URL is only available for 5 minutes after calling the <code>DescribeExport</code> operation.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time that the export was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The last date and time that the export was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeExportResponse:
    out: DescribeExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("exportId") is not None:
        out["export_id"] = data["exportId"]
    if data.get("resourceSpecification") is not None:
        import capo_lex_models_v2.types.export_resource_specification

        out["resource_specification"] = (
            capo_lex_models_v2.types.export_resource_specification._deserialize_json(
                data["resourceSpecification"]
            )
        )
    if data.get("fileFormat") is not None:
        import capo_lex_models_v2.types.import_export_file_format

        out["file_format"] = (
            capo_lex_models_v2.types.import_export_file_format._deserialize_json(
                data["fileFormat"]
            )
        )
    if data.get("exportStatus") is not None:
        import capo_lex_models_v2.types.export_status

        out["export_status"] = capo_lex_models_v2.types.export_status._deserialize_json(
            data["exportStatus"]
        )
    if data.get("failureReasons") is not None:
        import capo_lex_models_v2.types.failure_reasons

        out["failure_reasons"] = (
            capo_lex_models_v2.types.failure_reasons._deserialize_json(
                data["failureReasons"]
            )
        )
    if data.get("downloadUrl") is not None:
        out["download_url"] = data["downloadUrl"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    return out
