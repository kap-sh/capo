"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#GlueDataCatalogConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.database_arn


class GlueDataCatalogConfigurationDescription(TypedDict, closed=True):
    database_arn: "capo_kinesis_analytics_v2.types.database_arn.DatabaseARN"
    """<p>The Amazon Resource Name (ARN) of the database.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GlueDataCatalogConfigurationDescription:
    out: GlueDataCatalogConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("DatabaseARN") is not None:
        out["database_arn"] = data["DatabaseARN"]
    else:
        out["database_arn"] = ""
    return out
