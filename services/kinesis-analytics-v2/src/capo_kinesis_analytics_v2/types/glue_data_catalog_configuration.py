"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#GlueDataCatalogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.database_arn


class GlueDataCatalogConfiguration(TypedDict, closed=True):
    database_arn: "capo_kinesis_analytics_v2.types.database_arn.DatabaseARN"
    """<p>The Amazon Resource Name (ARN) of the database.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlueDataCatalogConfiguration) -> dict:
    out: dict = {}
    out["DatabaseARN"] = value["database_arn"]
    return out
