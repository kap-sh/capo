"""Generated from Smithy shape ``com.amazonaws.glue#LineageExport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_setting


class LineageExport(TypedDict, closed=True):
    s3_tables_export: NotRequired["capo_glue.types.export_setting.ExportSetting"]
    """<p>Whether lineage events are exported to S3 Tables. Valid values are <code>ENABLED</code> and <code>DISABLED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LineageExport) -> dict:
    out: dict = {}
    if "s3_tables_export" in value:
        import capo_glue.types.export_setting

        out["S3TablesExport"] = capo_glue.types.export_setting._serialize_aws_json_1_1(
            value["s3_tables_export"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LineageExport:
    out: LineageExport = {}  # type: ignore[typeddict-item]
    if data.get("S3TablesExport") is not None:
        import capo_glue.types.export_setting

        out["s3_tables_export"] = (
            capo_glue.types.export_setting._deserialize_aws_json_1_1(
                data["S3TablesExport"]
            )
        )
    return out
