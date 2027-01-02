"""Generated from Smithy shape ``com.amazonaws.athena#MonitoringConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.cloud_watch_logging_configuration
    import capo_athena.types.managed_logging_configuration
    import capo_athena.types.s3_logging_configuration


class MonitoringConfiguration(TypedDict, closed=True):
    cloud_watch_logging_configuration: NotRequired[
        "capo_athena.types.cloud_watch_logging_configuration.CloudWatchLoggingConfiguration"
    ]
    """<p>Configuration settings for delivering logs to Amazon CloudWatch log groups. </p>"""
    managed_logging_configuration: NotRequired[
        "capo_athena.types.managed_logging_configuration.ManagedLoggingConfiguration"
    ]
    """<p>Configuration settings for managed log persistence. </p>"""
    s3_logging_configuration: NotRequired[
        "capo_athena.types.s3_logging_configuration.S3LoggingConfiguration"
    ]
    """<p>Configuration settings for delivering logs to Amazon S3 buckets. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MonitoringConfiguration) -> dict:
    out: dict = {}
    if "cloud_watch_logging_configuration" in value:
        import capo_athena.types.cloud_watch_logging_configuration

        out["CloudWatchLoggingConfiguration"] = (
            capo_athena.types.cloud_watch_logging_configuration._serialize_json(
                value["cloud_watch_logging_configuration"]
            )
        )
    if "managed_logging_configuration" in value:
        import capo_athena.types.managed_logging_configuration

        out["ManagedLoggingConfiguration"] = (
            capo_athena.types.managed_logging_configuration._serialize_json(
                value["managed_logging_configuration"]
            )
        )
    if "s3_logging_configuration" in value:
        import capo_athena.types.s3_logging_configuration

        out["S3LoggingConfiguration"] = (
            capo_athena.types.s3_logging_configuration._serialize_json(
                value["s3_logging_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> MonitoringConfiguration:
    out: MonitoringConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLoggingConfiguration") is not None:
        import capo_athena.types.cloud_watch_logging_configuration

        out["cloud_watch_logging_configuration"] = (
            capo_athena.types.cloud_watch_logging_configuration._deserialize_json(
                data["CloudWatchLoggingConfiguration"]
            )
        )
    if data.get("ManagedLoggingConfiguration") is not None:
        import capo_athena.types.managed_logging_configuration

        out["managed_logging_configuration"] = (
            capo_athena.types.managed_logging_configuration._deserialize_json(
                data["ManagedLoggingConfiguration"]
            )
        )
    if data.get("S3LoggingConfiguration") is not None:
        import capo_athena.types.s3_logging_configuration

        out["s3_logging_configuration"] = (
            capo_athena.types.s3_logging_configuration._deserialize_json(
                data["S3LoggingConfiguration"]
            )
        )
    return out
