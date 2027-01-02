"""Generated from Smithy shape ``com.amazonaws.emr#SessionMonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.session_cloud_watch_logging_configuration
    import capo_emr.types.session_managed_logging_configuration
    import capo_emr.types.session_s3_logging_configuration


class SessionMonitoringConfiguration(TypedDict, closed=True):
    cloud_watch_logging_configuration: NotRequired[
        "capo_emr.types.session_cloud_watch_logging_configuration.SessionCloudWatchLoggingConfiguration"
    ]
    """<p>The CloudWatch Logs configuration for the session.</p>"""
    managed_logging_configuration: NotRequired[
        "capo_emr.types.session_managed_logging_configuration.SessionManagedLoggingConfiguration"
    ]
    """<p>The Amazon EMR-managed logging configuration for the session.</p>"""
    s3_logging_configuration: NotRequired[
        "capo_emr.types.session_s3_logging_configuration.SessionS3LoggingConfiguration"
    ]
    """<p>The Amazon S3 logging configuration for the session.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SessionMonitoringConfiguration) -> dict:
    out: dict = {}
    if "cloud_watch_logging_configuration" in value:
        import capo_emr.types.session_cloud_watch_logging_configuration

        out["CloudWatchLoggingConfiguration"] = (
            capo_emr.types.session_cloud_watch_logging_configuration._serialize_aws_json_1_1(
                value["cloud_watch_logging_configuration"]
            )
        )
    if "managed_logging_configuration" in value:
        import capo_emr.types.session_managed_logging_configuration

        out["ManagedLoggingConfiguration"] = (
            capo_emr.types.session_managed_logging_configuration._serialize_aws_json_1_1(
                value["managed_logging_configuration"]
            )
        )
    if "s3_logging_configuration" in value:
        import capo_emr.types.session_s3_logging_configuration

        out["S3LoggingConfiguration"] = (
            capo_emr.types.session_s3_logging_configuration._serialize_aws_json_1_1(
                value["s3_logging_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SessionMonitoringConfiguration:
    out: SessionMonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLoggingConfiguration") is not None:
        import capo_emr.types.session_cloud_watch_logging_configuration

        out["cloud_watch_logging_configuration"] = (
            capo_emr.types.session_cloud_watch_logging_configuration._deserialize_aws_json_1_1(
                data["CloudWatchLoggingConfiguration"]
            )
        )
    if data.get("ManagedLoggingConfiguration") is not None:
        import capo_emr.types.session_managed_logging_configuration

        out["managed_logging_configuration"] = (
            capo_emr.types.session_managed_logging_configuration._deserialize_aws_json_1_1(
                data["ManagedLoggingConfiguration"]
            )
        )
    if data.get("S3LoggingConfiguration") is not None:
        import capo_emr.types.session_s3_logging_configuration

        out["s3_logging_configuration"] = (
            capo_emr.types.session_s3_logging_configuration._deserialize_aws_json_1_1(
                data["S3LoggingConfiguration"]
            )
        )
    return out
