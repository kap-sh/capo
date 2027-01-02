"""Generated from Smithy shape ``com.amazonaws.glue#CatalogProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_lake_access_properties
    import capo_glue.types.iceberg_optimization_properties
    import capo_glue.types.parameters_map


class CatalogProperties(TypedDict, closed=True):
    data_lake_access_properties: NotRequired[
        "capo_glue.types.data_lake_access_properties.DataLakeAccessProperties"
    ]
    """<p>A <code>DataLakeAccessProperties</code> object that specifies properties to configure data lake access for your catalog resource in the Glue Data Catalog.</p>"""
    iceberg_optimization_properties: NotRequired[
        "capo_glue.types.iceberg_optimization_properties.IcebergOptimizationProperties"
    ]
    """<p>A structure that specifies Iceberg table optimization properties for the catalog. This includes configuration for compaction, retention, and orphan file deletion operations that can be applied to Iceberg tables in this catalog.</p>"""
    custom_properties: NotRequired["capo_glue.types.parameters_map.ParametersMap"]
    """<p>Additional key-value properties for the catalog, such as column statistics optimizations.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogProperties) -> dict:
    out: dict = {}
    if "data_lake_access_properties" in value:
        import capo_glue.types.data_lake_access_properties

        out["DataLakeAccessProperties"] = (
            capo_glue.types.data_lake_access_properties._serialize_aws_json_1_1(
                value["data_lake_access_properties"]
            )
        )
    if "iceberg_optimization_properties" in value:
        import capo_glue.types.iceberg_optimization_properties

        out["IcebergOptimizationProperties"] = (
            capo_glue.types.iceberg_optimization_properties._serialize_aws_json_1_1(
                value["iceberg_optimization_properties"]
            )
        )
    if "custom_properties" in value:
        import capo_glue.types.parameters_map

        out["CustomProperties"] = (
            capo_glue.types.parameters_map._serialize_aws_json_1_1(
                value["custom_properties"]
            )
        )
    return out
