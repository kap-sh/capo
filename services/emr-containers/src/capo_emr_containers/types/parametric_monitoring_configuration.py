"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ParametricMonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.managed_logs
    import capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration
    import capo_emr_containers.types.parametric_s3_monitoring_configuration
    import capo_emr_containers.types.template_parameter


class ParametricMonitoringConfiguration(TypedDict, closed=True):
    persistent_app_ui: NotRequired[
        "capo_emr_containers.types.template_parameter.TemplateParameter"
    ]
    """<p> Monitoring configurations for the persistent application UI.</p>"""
    cloud_watch_monitoring_configuration: NotRequired[
        "capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration.ParametricCloudWatchMonitoringConfiguration"
    ]
    """<p> Monitoring configurations for CloudWatch.</p>"""
    s3_monitoring_configuration: NotRequired[
        "capo_emr_containers.types.parametric_s3_monitoring_configuration.ParametricS3MonitoringConfiguration"
    ]
    """<p> Amazon S3 configuration for monitoring log publishing.</p>"""
    managed_logs: NotRequired["capo_emr_containers.types.managed_logs.ManagedLogs"]
    """<p>The managed logs configuration for the job run. Use this parameter to configure managed logs settings, such as whether logs can be retained by Amazon Web Services and the encryption key to use, through job template parameters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParametricMonitoringConfiguration) -> dict:
    out: dict = {}
    if "persistent_app_ui" in value:
        out["persistentAppUI"] = value["persistent_app_ui"]
    if "cloud_watch_monitoring_configuration" in value:
        import capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration

        out["cloudWatchMonitoringConfiguration"] = (
            capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration._serialize_json(
                value["cloud_watch_monitoring_configuration"]
            )
        )
    if "s3_monitoring_configuration" in value:
        import capo_emr_containers.types.parametric_s3_monitoring_configuration

        out["s3MonitoringConfiguration"] = (
            capo_emr_containers.types.parametric_s3_monitoring_configuration._serialize_json(
                value["s3_monitoring_configuration"]
            )
        )
    if "managed_logs" in value:
        import capo_emr_containers.types.managed_logs

        out["managedLogs"] = capo_emr_containers.types.managed_logs._serialize_json(
            value["managed_logs"]
        )
    return out


def _deserialize_json(data: dict) -> ParametricMonitoringConfiguration:
    out: ParametricMonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("persistentAppUI") is not None:
        out["persistent_app_ui"] = data["persistentAppUI"]
    if data.get("cloudWatchMonitoringConfiguration") is not None:
        import capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration

        out["cloud_watch_monitoring_configuration"] = (
            capo_emr_containers.types.parametric_cloud_watch_monitoring_configuration._deserialize_json(
                data["cloudWatchMonitoringConfiguration"]
            )
        )
    if data.get("s3MonitoringConfiguration") is not None:
        import capo_emr_containers.types.parametric_s3_monitoring_configuration

        out["s3_monitoring_configuration"] = (
            capo_emr_containers.types.parametric_s3_monitoring_configuration._deserialize_json(
                data["s3MonitoringConfiguration"]
            )
        )
    if data.get("managedLogs") is not None:
        import capo_emr_containers.types.managed_logs

        out["managed_logs"] = capo_emr_containers.types.managed_logs._deserialize_json(
            data["managedLogs"]
        )
    return out
