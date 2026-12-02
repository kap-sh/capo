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
def serialize_aws_json_1_1(value: DataQualityExportResult) -> dict:
    out: dict = {}
    if "s3_tables_export" in value:
        import capo_glue.types.export_setting

        out["S3TablesExport"] = capo_glue.types.export_setting.serialize_aws_json_1_1(
            value["s3_tables_export"]
        )
    if "s3_tables_export_state" in value:
        import capo_glue.types.s3_tables_export_state

        out["S3TablesExportState"] = (
            capo_glue.types.s3_tables_export_state.serialize_aws_json_1_1(
                value["s3_tables_export_state"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DataQualityExportResult:
    out: DataQualityExportResult = {}  # type: ignore[typeddict-item]
    if data.get("S3TablesExport") is not None:
        import capo_glue.types.export_setting

        out["s3_tables_export"] = (
            capo_glue.types.export_setting.deserialize_aws_json_1_1(
                data["S3TablesExport"]
            )
        )
    if data.get("S3TablesExportState") is not None:
        import capo_glue.types.s3_tables_export_state

        out["s3_tables_export_state"] = (
            capo_glue.types.s3_tables_export_state.deserialize_aws_json_1_1(
                data["S3TablesExportState"]
            )
        )
    return out
