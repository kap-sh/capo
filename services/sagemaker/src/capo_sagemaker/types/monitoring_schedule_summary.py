"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringScheduleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.monitoring_job_definition_name
    import capo_sagemaker.types.monitoring_schedule_arn
    import capo_sagemaker.types.monitoring_schedule_name
    import capo_sagemaker.types.monitoring_type
    import capo_sagemaker.types.schedule_status
    import capo_sagemaker.types.timestamp


class MonitoringScheduleSummary(TypedDict, closed=True):
    monitoring_schedule_name: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_name.MonitoringScheduleName"
    ]
    """<p>The name of the monitoring schedule.</p>"""
    monitoring_schedule_arn: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_arn.MonitoringScheduleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the monitoring schedule.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The creation time of the monitoring schedule.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The last time the monitoring schedule was modified.</p>"""
    monitoring_schedule_status: NotRequired[
        "capo_sagemaker.types.schedule_status.ScheduleStatus"
    ]
    """<p>The status of the monitoring schedule.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of the endpoint using the monitoring schedule.</p>"""
    monitoring_job_definition_name: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_name.MonitoringJobDefinitionName"
    ]
    """<p>The name of the monitoring job definition that the schedule is for.</p>"""
    monitoring_type: NotRequired["capo_sagemaker.types.monitoring_type.MonitoringType"]
    """<p>The type of the monitoring job definition that the schedule is for.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringScheduleSummary:
    out: MonitoringScheduleSummary = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringScheduleName") is not None:
        out["monitoring_schedule_name"] = data["MonitoringScheduleName"]
    if data.get("MonitoringScheduleArn") is not None:
        out["monitoring_schedule_arn"] = data["MonitoringScheduleArn"]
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
    if data.get("MonitoringScheduleStatus") is not None:
        import capo_sagemaker.types.schedule_status

        out["monitoring_schedule_status"] = (
            capo_sagemaker.types.schedule_status._deserialize_aws_json_1_1(
                data["MonitoringScheduleStatus"]
            )
        )
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("MonitoringJobDefinitionName") is not None:
        out["monitoring_job_definition_name"] = data["MonitoringJobDefinitionName"]
    if data.get("MonitoringType") is not None:
        import capo_sagemaker.types.monitoring_type

        out["monitoring_type"] = (
            capo_sagemaker.types.monitoring_type._deserialize_aws_json_1_1(
                data["MonitoringType"]
            )
        )
    return out
