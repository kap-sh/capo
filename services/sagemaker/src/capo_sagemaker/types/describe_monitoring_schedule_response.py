"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeMonitoringScheduleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.monitoring_execution_summary
    import capo_sagemaker.types.monitoring_schedule_arn
    import capo_sagemaker.types.monitoring_schedule_config
    import capo_sagemaker.types.monitoring_schedule_name
    import capo_sagemaker.types.monitoring_type
    import capo_sagemaker.types.schedule_status
    import capo_sagemaker.types.timestamp


class DescribeMonitoringScheduleResponse(TypedDict, closed=True):
    monitoring_schedule_arn: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_arn.MonitoringScheduleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the monitoring schedule.</p>"""
    monitoring_schedule_name: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_name.MonitoringScheduleName"
    ]
    """<p>Name of the monitoring schedule.</p>"""
    monitoring_schedule_status: NotRequired[
        "capo_sagemaker.types.schedule_status.ScheduleStatus"
    ]
    """<p>The status of an monitoring job.</p>"""
    monitoring_type: NotRequired["capo_sagemaker.types.monitoring_type.MonitoringType"]
    """<p>The type of the monitoring job that this schedule runs. This is one of the following values.</p> <ul> <li> <p> <code>DATA_QUALITY</code> - The schedule is for a data quality monitoring job.</p> </li> <li> <p> <code>MODEL_QUALITY</code> - The schedule is for a model quality monitoring job.</p> </li> <li> <p> <code>MODEL_BIAS</code> - The schedule is for a bias monitoring job.</p> </li> <li> <p> <code>MODEL_EXPLAINABILITY</code> - The schedule is for an explainability monitoring job.</p> </li> </ul>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>A string, up to one KB in size, that contains the reason a monitoring job failed, if it failed.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the monitoring job was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the monitoring job was last modified.</p>"""
    monitoring_schedule_config: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_config.MonitoringScheduleConfig"
    ]
    """<p>The configuration object that specifies the monitoring schedule and defines the monitoring job.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p> The name of the endpoint for the monitoring job.</p>"""
    last_monitoring_execution_summary: NotRequired[
        "capo_sagemaker.types.monitoring_execution_summary.MonitoringExecutionSummary"
    ]
    """<p>Describes metadata on the last execution to run, if there was one.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMonitoringScheduleResponse:
    out: DescribeMonitoringScheduleResponse = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringScheduleArn") is not None:
        out["monitoring_schedule_arn"] = data["MonitoringScheduleArn"]
    if data.get("MonitoringScheduleName") is not None:
        out["monitoring_schedule_name"] = data["MonitoringScheduleName"]
    if data.get("MonitoringScheduleStatus") is not None:
        import capo_sagemaker.types.schedule_status

        out["monitoring_schedule_status"] = (
            capo_sagemaker.types.schedule_status._deserialize_aws_json_1_1(
                data["MonitoringScheduleStatus"]
            )
        )
    if data.get("MonitoringType") is not None:
        import capo_sagemaker.types.monitoring_type

        out["monitoring_type"] = (
            capo_sagemaker.types.monitoring_type._deserialize_aws_json_1_1(
                data["MonitoringType"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("MonitoringScheduleConfig") is not None:
        import capo_sagemaker.types.monitoring_schedule_config

        out["monitoring_schedule_config"] = (
            capo_sagemaker.types.monitoring_schedule_config._deserialize_aws_json_1_1(
                data["MonitoringScheduleConfig"]
            )
        )
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("LastMonitoringExecutionSummary") is not None:
        import capo_sagemaker.types.monitoring_execution_summary

        out["last_monitoring_execution_summary"] = (
            capo_sagemaker.types.monitoring_execution_summary._deserialize_aws_json_1_1(
                data["LastMonitoringExecutionSummary"]
            )
        )
    return out
