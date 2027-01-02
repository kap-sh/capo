"""Generated from Smithy shape ``com.amazonaws.sagemaker#MonitoringJobDefinitionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_name
    import capo_sagemaker.types.monitoring_job_definition_arn
    import capo_sagemaker.types.monitoring_job_definition_name
    import capo_sagemaker.types.timestamp


class MonitoringJobDefinitionSummary(TypedDict, closed=True):
    monitoring_job_definition_name: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_name.MonitoringJobDefinitionName"
    ]
    """<p>The name of the monitoring job.</p>"""
    monitoring_job_definition_arn: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_arn.MonitoringJobDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the monitoring job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the monitoring job was created.</p>"""
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of the endpoint that the job monitors.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MonitoringJobDefinitionSummary:
    out: MonitoringJobDefinitionSummary = {}  # type: ignore[typeddict-item]
    if data.get("MonitoringJobDefinitionName") is not None:
        out["monitoring_job_definition_name"] = data["MonitoringJobDefinitionName"]
    if data.get("MonitoringJobDefinitionArn") is not None:
        out["monitoring_job_definition_arn"] = data["MonitoringJobDefinitionArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("EndpointName") is not None:
        out["endpoint_name"] = data["EndpointName"]
    return out
