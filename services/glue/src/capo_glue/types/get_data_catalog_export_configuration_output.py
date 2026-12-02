"""Generated from Smithy shape ``com.amazonaws.glue#GetDataCatalogExportConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.assets_export_result
    import capo_glue.types.created_at
    import capo_glue.types.data_quality_export_result
    import capo_glue.types.lineage_export_result
    import capo_glue.types.s3_tables_configuration_result
    import capo_glue.types.updated_at


class GetDataCatalogExportConfigurationOutput(TypedDict, closed=True):
    created_at: NotRequired["capo_glue.types.created_at.CreatedAt"]
    """<p>The timestamp at which the export configuration was created.</p>"""
    updated_at: NotRequired["capo_glue.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the export configuration was last updated.</p>"""
    s3_tables_configuration: NotRequired[
        "capo_glue.types.s3_tables_configuration_result.S3TablesConfigurationResult"
    ]
    """<p>The S3 Tables configuration for the export, including the table bucket that holds the exported catalog metadata and its encryption configuration.</p>"""
    assets: NotRequired["capo_glue.types.assets_export_result.AssetsExportResult"]
    """<p>The export setting and current export state for asset metadata.</p>"""
    lineage: NotRequired["capo_glue.types.lineage_export_result.LineageExportResult"]
    """<p>The export setting and current export state for lineage events.</p>"""
    data_quality: NotRequired[
        "capo_glue.types.data_quality_export_result.DataQualityExportResult"
    ]
    """<p>The export setting and current export state for data quality results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDataCatalogExportConfigurationOutput) -> dict:
    out: dict = {}
    if "created_at" in value:
        import capo_glue.types.created_at

        out["CreatedAt"] = capo_glue.types.created_at.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_glue.types.updated_at

        out["UpdatedAt"] = capo_glue.types.updated_at.serialize_aws_json_1_1(
            value["updated_at"]
        )
    if "s3_tables_configuration" in value:
        import capo_glue.types.s3_tables_configuration_result

        out["S3TablesConfiguration"] = (
            capo_glue.types.s3_tables_configuration_result.serialize_aws_json_1_1(
                value["s3_tables_configuration"]
            )
        )
    if "assets" in value:
        import capo_glue.types.assets_export_result

        out["Assets"] = capo_glue.types.assets_export_result.serialize_aws_json_1_1(
            value["assets"]
        )
    if "lineage" in value:
        import capo_glue.types.lineage_export_result

        out["Lineage"] = capo_glue.types.lineage_export_result.serialize_aws_json_1_1(
            value["lineage"]
        )
    if "data_quality" in value:
        import capo_glue.types.data_quality_export_result

        out["DataQuality"] = (
            capo_glue.types.data_quality_export_result.serialize_aws_json_1_1(
                value["data_quality"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDataCatalogExportConfigurationOutput:
    out: GetDataCatalogExportConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("CreatedAt") is not None:
        import capo_glue.types.created_at

        out["created_at"] = capo_glue.types.created_at.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_glue.types.updated_at

        out["updated_at"] = capo_glue.types.updated_at.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("S3TablesConfiguration") is not None:
        import capo_glue.types.s3_tables_configuration_result

        out["s3_tables_configuration"] = (
            capo_glue.types.s3_tables_configuration_result.deserialize_aws_json_1_1(
                data["S3TablesConfiguration"]
            )
        )
    if data.get("Assets") is not None:
        import capo_glue.types.assets_export_result

        out["assets"] = capo_glue.types.assets_export_result.deserialize_aws_json_1_1(
            data["Assets"]
        )
    if data.get("Lineage") is not None:
        import capo_glue.types.lineage_export_result

        out["lineage"] = capo_glue.types.lineage_export_result.deserialize_aws_json_1_1(
            data["Lineage"]
        )
    if data.get("DataQuality") is not None:
        import capo_glue.types.data_quality_export_result

        out["data_quality"] = (
            capo_glue.types.data_quality_export_result.deserialize_aws_json_1_1(
                data["DataQuality"]
            )
        )
    return out
