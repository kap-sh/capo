"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#GlueDataCatalogConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.database_arn


class GlueDataCatalogConfigurationUpdate(TypedDict, closed=True):
    database_arn_update: "capo_kinesis_analytics_v2.types.database_arn.DatabaseARN"
    """<p>The updated Amazon Resource Name (ARN) of the database.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlueDataCatalogConfigurationUpdate) -> dict:
    out: dict = {}
    out["DatabaseARNUpdate"] = value["database_arn_update"]
    return out
