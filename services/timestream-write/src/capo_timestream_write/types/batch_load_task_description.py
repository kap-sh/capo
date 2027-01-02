"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#BatchLoadTaskDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.batch_load_progress_report
    import capo_timestream_write.types.batch_load_status
    import capo_timestream_write.types.batch_load_task_id
    import capo_timestream_write.types.data_model_configuration
    import capo_timestream_write.types.data_source_configuration
    import capo_timestream_write.types.date
    import capo_timestream_write.types.record_version
    import capo_timestream_write.types.report_configuration
    import capo_timestream_write.types.resource_name
    import capo_timestream_write.types.string_value2048


class BatchLoadTaskDescription(TypedDict, closed=True):
    task_id: NotRequired[
        "capo_timestream_write.types.batch_load_task_id.BatchLoadTaskId"
    ]
    """<p>The ID of the batch load task.</p>"""
    error_message: NotRequired[
        "capo_timestream_write.types.string_value2048.StringValue2048"
    ]
    """<p></p>"""
    data_source_configuration: NotRequired[
        "capo_timestream_write.types.data_source_configuration.DataSourceConfiguration"
    ]
    """<p>Configuration details about the data source for a batch load task.</p>"""
    progress_report: NotRequired[
        "capo_timestream_write.types.batch_load_progress_report.BatchLoadProgressReport"
    ]
    """<p></p>"""
    report_configuration: NotRequired[
        "capo_timestream_write.types.report_configuration.ReportConfiguration"
    ]
    """<p>Report configuration for a batch load task. This contains details about where error reports are stored.</p>"""
    data_model_configuration: NotRequired[
        "capo_timestream_write.types.data_model_configuration.DataModelConfiguration"
    ]
    """<p>Data model configuration for a batch load task. This contains details about where a data model for a batch load task is stored.</p>"""
    target_database_name: NotRequired[
        "capo_timestream_write.types.resource_name.ResourceName"
    ]
    """<p></p>"""
    target_table_name: NotRequired[
        "capo_timestream_write.types.resource_name.ResourceName"
    ]
    """<p></p>"""
    task_status: NotRequired[
        "capo_timestream_write.types.batch_load_status.BatchLoadStatus"
    ]
    """<p>Status of the batch load task.</p>"""
    record_version: "capo_timestream_write.types.record_version.RecordVersion"
    """<p></p>"""
    creation_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream batch load task was created.</p>"""
    last_updated_time: NotRequired["capo_timestream_write.types.date.Date"]
    """<p>The time when the Timestream batch load task was last updated.</p>"""
    resumable_until: NotRequired["capo_timestream_write.types.date.Date"]
    """<p> </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchLoadTaskDescription:
    out: BatchLoadTaskDescription = {}  # type: ignore[typeddict-item]
    if data.get("TaskId") is not None:
        out["task_id"] = data["TaskId"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("DataSourceConfiguration") is not None:
        import capo_timestream_write.types.data_source_configuration

        out["data_source_configuration"] = (
            capo_timestream_write.types.data_source_configuration._deserialize_aws_json_1_0(
                data["DataSourceConfiguration"]
            )
        )
    if data.get("ProgressReport") is not None:
        import capo_timestream_write.types.batch_load_progress_report

        out["progress_report"] = (
            capo_timestream_write.types.batch_load_progress_report._deserialize_aws_json_1_0(
                data["ProgressReport"]
            )
        )
    if data.get("ReportConfiguration") is not None:
        import capo_timestream_write.types.report_configuration

        out["report_configuration"] = (
            capo_timestream_write.types.report_configuration._deserialize_aws_json_1_0(
                data["ReportConfiguration"]
            )
        )
    if data.get("DataModelConfiguration") is not None:
        import capo_timestream_write.types.data_model_configuration

        out["data_model_configuration"] = (
            capo_timestream_write.types.data_model_configuration._deserialize_aws_json_1_0(
                data["DataModelConfiguration"]
            )
        )
    if data.get("TargetDatabaseName") is not None:
        out["target_database_name"] = data["TargetDatabaseName"]
    if data.get("TargetTableName") is not None:
        out["target_table_name"] = data["TargetTableName"]
    if data.get("TaskStatus") is not None:
        import capo_timestream_write.types.batch_load_status

        out["task_status"] = (
            capo_timestream_write.types.batch_load_status._deserialize_aws_json_1_0(
                data["TaskStatus"]
            )
        )
    if data.get("RecordVersion") is not None:
        out["record_version"] = data["RecordVersion"]
    else:
        out["record_version"] = 0
    if data.get("CreationTime") is not None:
        import capo_timestream_write.types.date

        out["creation_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["CreationTime"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_timestream_write.types.date

        out["last_updated_time"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["LastUpdatedTime"]
            )
        )
    if data.get("ResumableUntil") is not None:
        import capo_timestream_write.types.date

        out["resumable_until"] = (
            capo_timestream_write.types.date._deserialize_aws_json_1_0(
                data["ResumableUntil"]
            )
        )
    return out
