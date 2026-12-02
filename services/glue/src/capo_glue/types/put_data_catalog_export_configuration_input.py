"""Generated from Smithy shape ``com.amazonaws.glue#PutDataCatalogExportConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.assets_export
    import capo_glue.types.data_quality_export
    import capo_glue.types.hash_string
    import capo_glue.types.lineage_export
    import capo_glue.types.s3_tables_configuration


class PutDataCatalogExportConfigurationInput(TypedDict, closed=True):
    client_token: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    s3_tables_configuration: NotRequired[
        "capo_glue.types.s3_tables_configuration.S3TablesConfiguration"
    ]
    """<p>The S3 Tables configuration for the export. The encryption configuration applies only when Glue creates the table bucket that holds the exported catalog metadata. If not specified, the default encryption settings are used.</p>"""
    assets: NotRequired["capo_glue.types.assets_export.AssetsExport"]
    """<p>The export setting for asset metadata. Set <code>S3TablesExport</code> to <code>ENABLED</code> to start exporting asset metadata to S3 Tables, or to <code>DISABLED</code> to stop exporting.</p>"""
    lineage: NotRequired["capo_glue.types.lineage_export.LineageExport"]
    """<p>The export setting for lineage events. Set <code>S3TablesExport</code> to <code>ENABLED</code> to start exporting lineage events to the <code>lineage.events</code> table in the same <code>aws-catalog</code> table bucket and with the same encryption configuration as the catalog metadata export, or to <code>DISABLED</code> to stop exporting.</p>"""
    data_quality: NotRequired["capo_glue.types.data_quality_export.DataQualityExport"]
    """<p>The export setting for data quality results. Set <code>S3TablesExport</code> to <code>ENABLED</code> to start exporting Glue Data Quality results to tables in the same <code>aws-catalog</code> table bucket and with the same encryption configuration as the catalog metadata export, or to <code>DISABLED</code> to stop exporting. Results produced before the export is enabled are not exported.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PutDataCatalogExportConfigurationInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "s3_tables_configuration" in value:
        import capo_glue.types.s3_tables_configuration

        out["S3TablesConfiguration"] = (
            capo_glue.types.s3_tables_configuration.serialize_aws_json_1_1(
                value["s3_tables_configuration"]
            )
        )
    if "assets" in value:
        import capo_glue.types.assets_export

        out["Assets"] = capo_glue.types.assets_export.serialize_aws_json_1_1(
            value["assets"]
        )
    if "lineage" in value:
        import capo_glue.types.lineage_export

        out["Lineage"] = capo_glue.types.lineage_export.serialize_aws_json_1_1(
            value["lineage"]
        )
    if "data_quality" in value:
        import capo_glue.types.data_quality_export

        out["DataQuality"] = capo_glue.types.data_quality_export.serialize_aws_json_1_1(
            value["data_quality"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> PutDataCatalogExportConfigurationInput:
    out: PutDataCatalogExportConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("S3TablesConfiguration") is not None:
        import capo_glue.types.s3_tables_configuration

        out["s3_tables_configuration"] = (
            capo_glue.types.s3_tables_configuration.deserialize_aws_json_1_1(
                data["S3TablesConfiguration"]
            )
        )
    if data.get("Assets") is not None:
        import capo_glue.types.assets_export

        out["assets"] = capo_glue.types.assets_export.deserialize_aws_json_1_1(
            data["Assets"]
        )
    if data.get("Lineage") is not None:
        import capo_glue.types.lineage_export

        out["lineage"] = capo_glue.types.lineage_export.deserialize_aws_json_1_1(
            data["Lineage"]
        )
    if data.get("DataQuality") is not None:
        import capo_glue.types.data_quality_export

        out["data_quality"] = (
            capo_glue.types.data_quality_export.deserialize_aws_json_1_1(
                data["DataQuality"]
            )
        )
    return out
