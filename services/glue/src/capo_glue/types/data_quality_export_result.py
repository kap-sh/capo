"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityExportResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_setting
    import capo_glue.types.s3_tables_export_state


class DataQualityExportResult(TypedDict, closed=True):
    s3_tables_export: NotRequired["capo_glue.types.export_setting.ExportSetting"]
    """<p>Whether data quality results are exported to S3 Tables. Valid values are <code>ENABLED</code> and <code>DISABLED</code>.</p>"""
    s3_tables_export_state: NotRequired[
        "capo_glue.types.s3_tables_export_state.S3TablesExportState"
    ]
    """<p>The current state of the data quality results export to S3 Tables. Data quality results are exported as they are produced, so this export has no <code>ENABLING</code> state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataQualityExportResult:
    out: DataQualityExportResult = {}  # type: ignore[typeddict-item]
    if data.get("S3TablesExport") is not None:
        import capo_glue.types.export_setting

        out["s3_tables_export"] = (
            capo_glue.types.export_setting._deserialize_aws_json_1_1(
                data["S3TablesExport"]
            )
        )
    if data.get("S3TablesExportState") is not None:
        import capo_glue.types.s3_tables_export_state

        out["s3_tables_export_state"] = (
            capo_glue.types.s3_tables_export_state._deserialize_aws_json_1_1(
                data["S3TablesExportState"]
            )
        )
    return out
