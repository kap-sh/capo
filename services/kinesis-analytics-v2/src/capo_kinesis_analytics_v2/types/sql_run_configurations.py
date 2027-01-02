"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#SqlRunConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.sql_run_configuration

SqlRunConfigurations: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.sql_run_configuration.SqlRunConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqlRunConfigurations) -> list:
    import capo_kinesis_analytics_v2.types.sql_run_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.sql_run_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out
