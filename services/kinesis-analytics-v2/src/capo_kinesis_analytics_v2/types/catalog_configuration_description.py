"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CatalogConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_kinesis_analytics_v2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_description


class CatalogConfigurationDescription(TypedDict, closed=True):
    glue_data_catalog_configuration_description: "capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_description.GlueDataCatalogConfigurationDescription"
    """<p>The configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CatalogConfigurationDescription:
    out: CatalogConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("GlueDataCatalogConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_description

        out["glue_data_catalog_configuration_description"] = (
            capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_description._deserialize_aws_json_1_1(
                data["GlueDataCatalogConfigurationDescription"]
            )
        )
    else:
        raise DeserializationError(
            "CatalogConfigurationDescription.glue_data_catalog_configuration_description required"
        )
    return out
