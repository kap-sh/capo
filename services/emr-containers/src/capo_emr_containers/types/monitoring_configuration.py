"""Generated from Smithy shape ``com.amazonaws.emrcontainers#MonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.cloud_watch_monitoring_configuration
    import capo_emr_containers.types.container_log_rotation_configuration
    import capo_emr_containers.types.managed_logs
    import capo_emr_containers.types.persistent_app_ui
    import capo_emr_containers.types.s3_monitoring_configuration


class MonitoringConfiguration(TypedDict, closed=True):
    managed_logs: NotRequired["capo_emr_containers.types.managed_logs.ManagedLogs"]
    """<p>The entity that controls configuration for managed logs.</p>"""
    persistent_app_ui: NotRequired[
        "capo_emr_containers.types.persistent_app_ui.PersistentAppUI"
    ]
    """<p>Monitoring configurations for the persistent application UI. </p>"""
    cloud_watch_monitoring_configuration: NotRequired[
        "capo_emr_containers.types.cloud_watch_monitoring_configuration.CloudWatchMonitoringConfiguration"
    ]
    """<p>Monitoring configurations for CloudWatch.</p>"""
    s3_monitoring_configuration: NotRequired[
        "capo_emr_containers.types.s3_monitoring_configuration.S3MonitoringConfiguration"
    ]
    """<p>Amazon S3 configuration for monitoring log publishing.</p>"""
    container_log_rotation_configuration: NotRequired[
        "capo_emr_containers.types.container_log_rotation_configuration.ContainerLogRotationConfiguration"
    ]
    """<p>Enable or disable container log rotation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MonitoringConfiguration) -> dict:
    out: dict = {}
    if "managed_logs" in value:
        import capo_emr_containers.types.managed_logs

        out["managedLogs"] = capo_emr_containers.types.managed_logs._serialize_json(
            value["managed_logs"]
        )
    if "persistent_app_ui" in value:
        import capo_emr_containers.types.persistent_app_ui

        out["persistentAppUI"] = (
            capo_emr_containers.types.persistent_app_ui._serialize_json(
                value["persistent_app_ui"]
            )
        )
    if "cloud_watch_monitoring_configuration" in value:
        import capo_emr_containers.types.cloud_watch_monitoring_configuration

        out["cloudWatchMonitoringConfiguration"] = (
            capo_emr_containers.types.cloud_watch_monitoring_configuration._serialize_json(
                value["cloud_watch_monitoring_configuration"]
            )
        )
    if "s3_monitoring_configuration" in value:
        import capo_emr_containers.types.s3_monitoring_configuration

        out["s3MonitoringConfiguration"] = (
            capo_emr_containers.types.s3_monitoring_configuration._serialize_json(
                value["s3_monitoring_configuration"]
            )
        )
    if "container_log_rotation_configuration" in value:
        import capo_emr_containers.types.container_log_rotation_configuration

        out["containerLogRotationConfiguration"] = (
            capo_emr_containers.types.container_log_rotation_configuration._serialize_json(
                value["container_log_rotation_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MonitoringConfiguration:
    out: MonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("managedLogs") is not None:
        import capo_emr_containers.types.managed_logs

        out["managed_logs"] = capo_emr_containers.types.managed_logs._deserialize_json(
            data["managedLogs"]
        )
    if data.get("persistentAppUI") is not None:
        import capo_emr_containers.types.persistent_app_ui

        out["persistent_app_ui"] = (
            capo_emr_containers.types.persistent_app_ui._deserialize_json(
                data["persistentAppUI"]
            )
        )
    if data.get("cloudWatchMonitoringConfiguration") is not None:
        import capo_emr_containers.types.cloud_watch_monitoring_configuration

        out["cloud_watch_monitoring_configuration"] = (
            capo_emr_containers.types.cloud_watch_monitoring_configuration._deserialize_json(
                data["cloudWatchMonitoringConfiguration"]
            )
        )
    if data.get("s3MonitoringConfiguration") is not None:
        import capo_emr_containers.types.s3_monitoring_configuration

        out["s3_monitoring_configuration"] = (
            capo_emr_containers.types.s3_monitoring_configuration._deserialize_json(
                data["s3MonitoringConfiguration"]
            )
        )
    if data.get("containerLogRotationConfiguration") is not None:
        import capo_emr_containers.types.container_log_rotation_configuration

        out["container_log_rotation_configuration"] = (
            capo_emr_containers.types.container_log_rotation_configuration._deserialize_json(
                data["containerLogRotationConfiguration"]
            )
        )
    return out
