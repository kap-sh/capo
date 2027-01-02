"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_cloud_watch_logs_log_configuration
    import capo_fis.types.experiment_s3_log_configuration
    import capo_fis.types.log_schema_version


class ExperimentLogConfiguration(TypedDict, closed=True):
    cloud_watch_logs_configuration: NotRequired[
        "capo_fis.types.experiment_cloud_watch_logs_log_configuration.ExperimentCloudWatchLogsLogConfiguration"
    ]
    """<p>The configuration for experiment logging to Amazon CloudWatch Logs.</p>"""
    s3_configuration: NotRequired[
        "capo_fis.types.experiment_s3_log_configuration.ExperimentS3LogConfiguration"
    ]
    """<p>The configuration for experiment logging to Amazon S3.</p>"""
    log_schema_version: NotRequired[
        "capo_fis.types.log_schema_version.LogSchemaVersion"
    ]
    """<p>The schema version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentLogConfiguration:
    out: ExperimentLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("cloudWatchLogsConfiguration") is not None:
        import capo_fis.types.experiment_cloud_watch_logs_log_configuration

        out["cloud_watch_logs_configuration"] = (
            capo_fis.types.experiment_cloud_watch_logs_log_configuration._deserialize_json(
                data["cloudWatchLogsConfiguration"]
            )
        )
    if data.get("s3Configuration") is not None:
        import capo_fis.types.experiment_s3_log_configuration

        out["s3_configuration"] = (
            capo_fis.types.experiment_s3_log_configuration._deserialize_json(
                data["s3Configuration"]
            )
        )
    if data.get("logSchemaVersion") is not None:
        out["log_schema_version"] = data["logSchemaVersion"]
    return out
