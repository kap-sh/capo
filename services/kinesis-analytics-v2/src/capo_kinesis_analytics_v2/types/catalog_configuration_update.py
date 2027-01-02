"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#CatalogConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_update


class CatalogConfigurationUpdate(TypedDict, closed=True):
    glue_data_catalog_configuration_update: "capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_update.GlueDataCatalogConfigurationUpdate"
    """<p>Updates to the configuration parameters for the default Amazon Glue database. You use this database for SQL queries that you write in a Managed Service for Apache Flink Studio notebook.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CatalogConfigurationUpdate) -> dict:
    out: dict = {}
    import capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_update

    out["GlueDataCatalogConfigurationUpdate"] = (
        capo_kinesis_analytics_v2.types.glue_data_catalog_configuration_update._serialize_aws_json_1_1(
            value["glue_data_catalog_configuration_update"]
        )
    )
    return out
