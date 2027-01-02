"""Generated from Smithy shape ``com.amazonaws.emrserverless#MonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.cloud_watch_logging_configuration
    import capo_emr_serverless.types.managed_persistence_monitoring_configuration
    import capo_emr_serverless.types.prometheus_monitoring_configuration
    import capo_emr_serverless.types.s3_monitoring_configuration


class MonitoringConfiguration(TypedDict, closed=True):
    s3_monitoring_configuration: NotRequired[
        "capo_emr_serverless.types.s3_monitoring_configuration.S3MonitoringConfiguration"
    ]
    """<p>The Amazon S3 configuration for monitoring log publishing.</p>"""
    managed_persistence_monitoring_configuration: NotRequired[
        "capo_emr_serverless.types.managed_persistence_monitoring_configuration.ManagedPersistenceMonitoringConfiguration"
    ]
    """<p>The managed log persistence configuration for a job run.</p>"""
    cloud_watch_logging_configuration: NotRequired[
        "capo_emr_serverless.types.cloud_watch_logging_configuration.CloudWatchLoggingConfiguration"
    ]
    """<p>The Amazon CloudWatch configuration for monitoring logs. You can configure your jobs to send log information to CloudWatch.</p>"""
    prometheus_monitoring_configuration: NotRequired[
        "capo_emr_serverless.types.prometheus_monitoring_configuration.PrometheusMonitoringConfiguration"
    ]
    """<p>The monitoring configuration object you can configure to send metrics to Amazon Managed Service for Prometheus for a job run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MonitoringConfiguration) -> dict:
    out: dict = {}
    if "s3_monitoring_configuration" in value:
        import capo_emr_serverless.types.s3_monitoring_configuration

        out["s3MonitoringConfiguration"] = (
            capo_emr_serverless.types.s3_monitoring_configuration._serialize_json(
                value["s3_monitoring_configuration"]
            )
        )
    if "managed_persistence_monitoring_configuration" in value:
        import capo_emr_serverless.types.managed_persistence_monitoring_configuration

        out["managedPersistenceMonitoringConfiguration"] = (
            capo_emr_serverless.types.managed_persistence_monitoring_configuration._serialize_json(
                value["managed_persistence_monitoring_configuration"]
            )
        )
    if "cloud_watch_logging_configuration" in value:
        import capo_emr_serverless.types.cloud_watch_logging_configuration

        out["cloudWatchLoggingConfiguration"] = (
            capo_emr_serverless.types.cloud_watch_logging_configuration._serialize_json(
                value["cloud_watch_logging_configuration"]
            )
        )
    if "prometheus_monitoring_configuration" in value:
        import capo_emr_serverless.types.prometheus_monitoring_configuration

        out["prometheusMonitoringConfiguration"] = (
            capo_emr_serverless.types.prometheus_monitoring_configuration._serialize_json(
                value["prometheus_monitoring_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MonitoringConfiguration:
    out: MonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("s3MonitoringConfiguration") is not None:
        import capo_emr_serverless.types.s3_monitoring_configuration

        out["s3_monitoring_configuration"] = (
            capo_emr_serverless.types.s3_monitoring_configuration._deserialize_json(
                data["s3MonitoringConfiguration"]
            )
        )
    if data.get("managedPersistenceMonitoringConfiguration") is not None:
        import capo_emr_serverless.types.managed_persistence_monitoring_configuration

        out["managed_persistence_monitoring_configuration"] = (
            capo_emr_serverless.types.managed_persistence_monitoring_configuration._deserialize_json(
                data["managedPersistenceMonitoringConfiguration"]
            )
        )
    if data.get("cloudWatchLoggingConfiguration") is not None:
        import capo_emr_serverless.types.cloud_watch_logging_configuration

        out["cloud_watch_logging_configuration"] = (
            capo_emr_serverless.types.cloud_watch_logging_configuration._deserialize_json(
                data["cloudWatchLoggingConfiguration"]
            )
        )
    if data.get("prometheusMonitoringConfiguration") is not None:
        import capo_emr_serverless.types.prometheus_monitoring_configuration

        out["prometheus_monitoring_configuration"] = (
            capo_emr_serverless.types.prometheus_monitoring_configuration._deserialize_json(
                data["prometheusMonitoringConfiguration"]
            )
        )
    return out
