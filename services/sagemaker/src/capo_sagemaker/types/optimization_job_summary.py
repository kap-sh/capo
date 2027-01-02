"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.optimization_job_arn
    import capo_sagemaker.types.optimization_job_deployment_instance_type
    import capo_sagemaker.types.optimization_job_max_instance_count
    import capo_sagemaker.types.optimization_job_status
    import capo_sagemaker.types.optimization_types
    import capo_sagemaker.types.timestamp


class OptimizationJobSummary(TypedDict, closed=True):
    optimization_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name that you assigned to the optimization job.</p>"""
    optimization_job_arn: NotRequired[
        "capo_sagemaker.types.optimization_job_arn.OptimizationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the optimization job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The time when you created the optimization job.</p>"""
    optimization_job_status: NotRequired[
        "capo_sagemaker.types.optimization_job_status.OptimizationJobStatus"
    ]
    """<p>The current status of the optimization job.</p>"""
    optimization_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the optimization job started.</p>"""
    optimization_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the optimization job finished processing.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The time when the optimization job was last updated.</p>"""
    deployment_instance_type: NotRequired[
        "capo_sagemaker.types.optimization_job_deployment_instance_type.OptimizationJobDeploymentInstanceType"
    ]
    """<p>The type of instance that hosts the optimized model that you create with the optimization job.</p>"""
    max_instance_count: NotRequired[
        "capo_sagemaker.types.optimization_job_max_instance_count.OptimizationJobMaxInstanceCount"
    ]
    """<p>The maximum number of instances to use for the optimization job.</p>"""
    optimization_types: NotRequired[
        "capo_sagemaker.types.optimization_types.OptimizationTypes"
    ]
    """<p>The optimization techniques that are applied by the optimization job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OptimizationJobSummary:
    out: OptimizationJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("OptimizationJobName") is not None:
        out["optimization_job_name"] = data["OptimizationJobName"]
    if data.get("OptimizationJobArn") is not None:
        out["optimization_job_arn"] = data["OptimizationJobArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("OptimizationJobStatus") is not None:
        import capo_sagemaker.types.optimization_job_status

        out["optimization_job_status"] = (
            capo_sagemaker.types.optimization_job_status._deserialize_aws_json_1_1(
                data["OptimizationJobStatus"]
            )
        )
    if data.get("OptimizationStartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["optimization_start_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["OptimizationStartTime"]
            )
        )
    if data.get("OptimizationEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["optimization_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["OptimizationEndTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("DeploymentInstanceType") is not None:
        import capo_sagemaker.types.optimization_job_deployment_instance_type

        out["deployment_instance_type"] = (
            capo_sagemaker.types.optimization_job_deployment_instance_type._deserialize_aws_json_1_1(
                data["DeploymentInstanceType"]
            )
        )
    if data.get("MaxInstanceCount") is not None:
        out["max_instance_count"] = data["MaxInstanceCount"]
    if data.get("OptimizationTypes") is not None:
        import capo_sagemaker.types.optimization_types

        out["optimization_types"] = (
            capo_sagemaker.types.optimization_types._deserialize_aws_json_1_1(
                data["OptimizationTypes"]
            )
        )
    return out
