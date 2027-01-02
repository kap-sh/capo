"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#UpdateExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.export_resource_specification
    import capo_lex_models_v2.types.export_status
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.import_export_file_format
    import capo_lex_models_v2.types.timestamp


class UpdateExportResponse(TypedDict, closed=True):
    export_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier Amazon Lex assigned to the export.</p>"""
    resource_specification: NotRequired[
        "capo_lex_models_v2.types.export_resource_specification.ExportResourceSpecification"
    ]
    """<p>A description of the type of resource that was exported, either a bot or a bot locale.</p>"""
    file_format: NotRequired[
        "capo_lex_models_v2.types.import_export_file_format.ImportExportFileFormat"
    ]
    """<p>The file format used for the files that define the resource. The <code>TSV</code> format is required to export a custom vocabulary only; otherwise use <code>LexJson</code> format.</p>"""
    export_status: NotRequired["capo_lex_models_v2.types.export_status.ExportStatus"]
    """<p>The status of the export. When the status is <code>Completed</code> the export archive is available for download.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time that the export was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>The date and time that the export was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateExportResponse:
    out: UpdateExportResponse = {}  # type: ignore[typeddict-item]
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
