"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ExportMetadataModelAssessmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.export_metadata_model_assessment_result_entry


class ExportMetadataModelAssessmentResponse(TypedDict, closed=True):
    pdf_report: NotRequired[
        "capo_database_migration_service.types.export_metadata_model_assessment_result_entry.ExportMetadataModelAssessmentResultEntry"
    ]
    """<p>The Amazon S3 details for an assessment exported in PDF format.</p>"""
    csv_report: NotRequired[
        "capo_database_migration_service.types.export_metadata_model_assessment_result_entry.ExportMetadataModelAssessmentResultEntry"
    ]
    """<p>The Amazon S3 details for an assessment exported in CSV format.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExportMetadataModelAssessmentResponse:
    out: ExportMetadataModelAssessmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("PdfReport") is not None:
        import capo_database_migration_service.types.export_metadata_model_assessment_result_entry

        out["pdf_report"] = (
            capo_database_migration_service.types.export_metadata_model_assessment_result_entry._deserialize_aws_json_1_1(
                data["PdfReport"]
            )
        )
    if data.get("CsvReport") is not None:
        import capo_database_migration_service.types.export_metadata_model_assessment_result_entry

        out["csv_report"] = (
            capo_database_migration_service.types.export_metadata_model_assessment_result_entry._deserialize_aws_json_1_1(
                data["CsvReport"]
            )
        )
    return out
