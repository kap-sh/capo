"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#S3TablesIntegration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.s3_tables_datasource_name
    import capo_cloudwatch_logs.types.s3_tables_datasource_type


class S3TablesIntegration(TypedDict, closed=True):
    datasource_name: NotRequired[
        "capo_cloudwatch_logs.types.s3_tables_datasource_name.S3TablesDatasourceName"
    ]
    """<p>The name of the S3 Tables datasource.</p>"""
    datasource_type: NotRequired[
        "capo_cloudwatch_logs.types.s3_tables_datasource_type.S3TablesDatasourceType"
    ]
    """<p>The type of the S3 Tables datasource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> S3TablesIntegration:
    out: S3TablesIntegration = {}  # type: ignore[typeddict-item]
    if data.get("datasourceName") is not None:
        out["datasource_name"] = data["datasourceName"]
    if data.get("datasourceType") is not None:
        out["datasource_type"] = data["datasourceType"]
    return out
