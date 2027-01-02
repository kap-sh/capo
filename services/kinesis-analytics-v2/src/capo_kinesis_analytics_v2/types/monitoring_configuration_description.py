"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#MonitoringConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.configuration_type
    import capo_kinesis_analytics_v2.types.log_level
    import capo_kinesis_analytics_v2.types.metrics_level


class MonitoringConfigurationDescription(TypedDict, closed=True):
    configuration_type: NotRequired[
        "capo_kinesis_analytics_v2.types.configuration_type.ConfigurationType"
    ]
    """<p>Describes whether to use the default CloudWatch logging configuration for an application.</p>"""
    metrics_level: NotRequired[
        "capo_kinesis_analytics_v2.types.metrics_level.MetricsLevel"
    ]
    """<p>Describes the granularity of the CloudWatch Logs for an application.</p>"""
    log_level: NotRequired["capo_kinesis_analytics_v2.types.log_level.LogLevel"]
    """<p>Describes the verbosity of the CloudWatch Logs for an application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringConfigurationDescription:
    out: MonitoringConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationType") is not None:
        import capo_kinesis_analytics_v2.types.configuration_type

        out["configuration_type"] = (
            capo_kinesis_analytics_v2.types.configuration_type._deserialize_aws_json_1_1(
                data["ConfigurationType"]
            )
        )
    if data.get("MetricsLevel") is not None:
        import capo_kinesis_analytics_v2.types.metrics_level

        out["metrics_level"] = (
            capo_kinesis_analytics_v2.types.metrics_level._deserialize_aws_json_1_1(
                data["MetricsLevel"]
            )
        )
    if data.get("LogLevel") is not None:
        import capo_kinesis_analytics_v2.types.log_level

        out["log_level"] = (
            capo_kinesis_analytics_v2.types.log_level._deserialize_aws_json_1_1(
                data["LogLevel"]
            )
        )
    return out
