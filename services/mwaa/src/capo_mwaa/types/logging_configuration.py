"""Generated from Smithy shape ``com.amazonaws.mwaa#LoggingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.module_logging_configuration


class LoggingConfiguration(TypedDict, closed=True):
    dag_processing_logs: NotRequired[
        "capo_mwaa.types.module_logging_configuration.ModuleLoggingConfiguration"
    ]
    """<p>The Airflow DAG processing logs published to CloudWatch Logs and the log level.</p>"""
    scheduler_logs: NotRequired[
        "capo_mwaa.types.module_logging_configuration.ModuleLoggingConfiguration"
    ]
    """<p>The Airflow scheduler logs published to CloudWatch Logs and the log level.</p>"""
    webserver_logs: NotRequired[
        "capo_mwaa.types.module_logging_configuration.ModuleLoggingConfiguration"
    ]
    """<p>The Airflow web server logs published to CloudWatch Logs and the log level.</p>"""
    worker_logs: NotRequired[
        "capo_mwaa.types.module_logging_configuration.ModuleLoggingConfiguration"
    ]
    """<p>The Airflow worker logs published to CloudWatch Logs and the log level.</p>"""
    task_logs: NotRequired[
        "capo_mwaa.types.module_logging_configuration.ModuleLoggingConfiguration"
    ]
    """<p>The Airflow task logs published to CloudWatch Logs and the log level.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoggingConfiguration:
    out: LoggingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DagProcessingLogs") is not None:
        import capo_mwaa.types.module_logging_configuration

        out["dag_processing_logs"] = (
            capo_mwaa.types.module_logging_configuration._deserialize_json(
                data["DagProcessingLogs"]
            )
        )
    if data.get("SchedulerLogs") is not None:
        import capo_mwaa.types.module_logging_configuration

        out["scheduler_logs"] = (
            capo_mwaa.types.module_logging_configuration._deserialize_json(
                data["SchedulerLogs"]
            )
        )
    if data.get("WebserverLogs") is not None:
        import capo_mwaa.types.module_logging_configuration

        out["webserver_logs"] = (
            capo_mwaa.types.module_logging_configuration._deserialize_json(
                data["WebserverLogs"]
            )
        )
    if data.get("WorkerLogs") is not None:
        import capo_mwaa.types.module_logging_configuration

        out["worker_logs"] = (
            capo_mwaa.types.module_logging_configuration._deserialize_json(
                data["WorkerLogs"]
            )
        )
    if data.get("TaskLogs") is not None:
        import capo_mwaa.types.module_logging_configuration

        out["task_logs"] = (
            capo_mwaa.types.module_logging_configuration._deserialize_json(
                data["TaskLogs"]
            )
        )
    return out
