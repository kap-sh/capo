"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.execution_status
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.monitoring_job_definition_name
    import capo_sagemaker.types.monitoring_schedule_name
    import capo_sagemaker.types.monitoring_type
    import capo_sagemaker.types.processing_job_arn
    import capo_sagemaker.types.timestamp


class MonitoringExecutionSummary(TypedDict, closed=True):
    monitoring_schedule_name: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_name.MonitoringScheduleName"
    ]
    """<p>The name of the monitoring schedule.</p>"""
    scheduled_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time the monitoring job was scheduled.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the monitoring job was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates the last time the monitoring job was modified.</p>"""
    monitoring_execution_status: NotRequired[
        "capo_sagemaker.types.execution_status.ExecutionStatus"
    ]
    """<p>The status of the monitoring job.</p>"""
    processing_job_arn: NotRequired[
        "capo_sagemaker.types.processing_job_arn.ProcessingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the monitoring job.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of the endpoint used to run the monitoring job.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>Contains the reason a monitoring job failed, if it failed.</p>"""
    monitoring_job_definition_name: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_name.MonitoringJobDefinitionName"
    ]
    """<p>The name of the monitoring job.</p>"""
    monitoring_type: NotRequired["capo_sagemaker.types.monitoring_type.MonitoringType"]
    """<p>The type of the monitoring job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringExecutionSummary:
    out: MonitoringExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringScheduleName") is not None:
        out["monitoring_schedule_name"] = data["MonitoringScheduleName"]
    if data.get("ScheduledTime") is not None:
        import capo_sagemaker.types.timestamp

        out["scheduled_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ScheduledTime"]
            )
        )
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
    if data.get("MonitoringExecutionStatus") is not None:
        import capo_sagemaker.types.execution_status

        out["monitoring_execution_status"] = (
            capo_sagemaker.types.execution_status._deserialize_aws_json_1_1(
                data["MonitoringExecutionStatus"]
            )
        )
    if data.get("ProcessingJobArn") is not None:
        out["processing_job_arn"] = data["ProcessingJobArn"]
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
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
