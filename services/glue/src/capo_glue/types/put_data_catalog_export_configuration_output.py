"""Generated from Smithy shape ``com.amazonaws.glue#PutDataCatalogExportConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.assets_export
    import capo_glue.types.data_quality_export
    import capo_glue.types.lineage_export
    import capo_glue.types.s3_tables_configuration


class PutDataCatalogExportConfigurationOutput(TypedDict, closed=True):
    s3_tables_configuration: NotRequired[
        "capo_glue.types.s3_tables_configuration.S3TablesConfiguration"
    ]
    """<p>The S3 Tables configuration for the export.</p>"""
    assets: NotRequired["capo_glue.types.assets_export.AssetsExport"]
    """<p>The export setting for asset metadata.</p>"""
    lineage: NotRequired["capo_glue.types.lineage_export.LineageExport"]
    """<p>The export setting for lineage events.</p>"""
    data_quality: NotRequired["capo_glue.types.data_quality_export.DataQualityExport"]
    """<p>The export setting for data quality results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutDataCatalogExportConfigurationOutput:
    out: PutDataCatalogExportConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("S3TablesConfiguration") is not None:
        import capo_glue.types.s3_tables_configuration

        out["s3_tables_configuration"] = (
            capo_glue.types.s3_tables_configuration._deserialize_aws_json_1_1(
                data["S3TablesConfiguration"]
            )
        )
    if data.get("Assets") is not None:
        import capo_glue.types.assets_export

        out["assets"] = capo_glue.types.assets_export._deserialize_aws_json_1_1(
            data["Assets"]
        )
    if data.get("Lineage") is not None:
        import capo_glue.types.lineage_export

        out["lineage"] = capo_glue.types.lineage_export._deserialize_aws_json_1_1(
            data["Lineage"]
        )
    if data.get("DataQuality") is not None:
        import capo_glue.types.data_quality_export

        out["data_quality"] = (
            capo_glue.types.data_quality_export._deserialize_aws_json_1_1(
                data["DataQuality"]
            )
        )
    return out
