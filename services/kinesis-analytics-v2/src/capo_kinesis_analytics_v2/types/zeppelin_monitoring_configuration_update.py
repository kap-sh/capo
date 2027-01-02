"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ZeppelinMonitoringConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.log_level


class ZeppelinMonitoringConfigurationUpdate(TypedDict, closed=True):
    log_level_update: "capo_kinesis_analytics_v2.types.log_level.LogLevel"
    """<p>Updates to the logging level for Apache Zeppelin within a Managed Service for Apache Flink Studio notebook.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ZeppelinMonitoringConfigurationUpdate) -> dict:
    out: dict = {}
    import capo_kinesis_analytics_v2.types.log_level

    out["LogLevelUpdate"] = (
        capo_kinesis_analytics_v2.types.log_level._serialize_aws_json_1_1(
            value["log_level_update"]
        )
    )
    return out
