"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeOptimizationJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.optimization_configs
    import capo_sagemaker.types.optimization_job_arn
    import capo_sagemaker.types.optimization_job_deployment_instance_type
    import capo_sagemaker.types.optimization_job_environment_variables
    import capo_sagemaker.types.optimization_job_max_instance_count
    import capo_sagemaker.types.optimization_job_model_source
    import capo_sagemaker.types.optimization_job_output_config
    import capo_sagemaker.types.optimization_job_status
    import capo_sagemaker.types.optimization_job_training_plan_arns
    import capo_sagemaker.types.optimization_output
    import capo_sagemaker.types.optimization_vpc_config
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.stopping_condition
    import capo_sagemaker.types.timestamp


class DescribeOptimizationJobResponse(TypedDict, closed=True):
    optimization_job_arn: NotRequired[
        "capo_sagemaker.types.optimization_job_arn.OptimizationJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the optimization job.</p>"""
    optimization_job_status: NotRequired[
        "capo_sagemaker.types.optimization_job_status.OptimizationJobStatus"
    ]
    """<p>The current status of the optimization job.</p>"""
    optimization_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the optimization job started.</p>"""
    optimization_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the optimization job finished processing.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>The time when you created the optimization job.</p>"""
    last_modified_time: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>The time when the optimization job was last updated.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the optimization job status is <code>FAILED</code>, the reason for the failure.</p>"""
    optimization_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name that you assigned to the optimization job.</p>"""
    model_source: NotRequired[
        "capo_sagemaker.types.optimization_job_model_source.OptimizationJobModelSource"
    ]
    """<p>The location of the source model to optimize with an optimization job.</p>"""
    optimization_environment: NotRequired[
        "capo_sagemaker.types.optimization_job_environment_variables.OptimizationJobEnvironmentVariables"
    ]
    """<p>The environment variables to set in the model container.</p>"""
    deployment_instance_type: NotRequired[
        "capo_sagemaker.types.optimization_job_deployment_instance_type.OptimizationJobDeploymentInstanceType"
    ]
    """<p>The type of instance that hosts the optimized model that you create with the optimization job.</p>"""
    max_instance_count: NotRequired[
        "capo_sagemaker.types.optimization_job_max_instance_count.OptimizationJobMaxInstanceCount"
    ]
    """<p>The maximum number of instances to use for the optimization job.</p>"""
    optimization_configs: NotRequired[
        "capo_sagemaker.types.optimization_configs.OptimizationConfigs"
    ]
    """<p>Settings for each of the optimization techniques that the job applies.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.optimization_job_output_config.OptimizationJobOutputConfig"
    ]
    """<p>Details for where to store the optimized model that you create with the optimization job.</p>"""
    optimization_output: NotRequired[
        "capo_sagemaker.types.optimization_output.OptimizationOutput"
    ]
    """<p>Output values produced by an optimization job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the IAM role that you assigned to the optimization job.</p>"""
    stopping_condition: NotRequired[
        "capo_sagemaker.types.stopping_condition.StoppingCondition"
    ]
    vpc_config: NotRequired[
        "capo_sagemaker.types.optimization_vpc_config.OptimizationVpcConfig"
    ]
    """<p>A VPC in Amazon VPC that your optimized model has access to.</p>"""
    training_plan_arns: NotRequired[
        "capo_sagemaker.types.optimization_job_training_plan_arns.OptimizationJobTrainingPlanArns"
    ]
    """<p>The Amazon Resource Name (ARN) of the training plan associated with this optimization job. This field appears only when you specified a training plan when you created the job. Optimization jobs that use on-demand capacity don't return this field.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeOptimizationJobResponse:
    out: DescribeOptimizationJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("OptimizationJobArn") is not None:
        out["optimization_job_arn"] = data["OptimizationJobArn"]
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
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.creation_time

        out["creation_time"] = (
            capo_sagemaker.types.creation_time._deserialize_aws_json_1_1(
                data["CreationTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.last_modified_time

        out["last_modified_time"] = (
            capo_sagemaker.types.last_modified_time._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("OptimizationJobName") is not None:
        out["optimization_job_name"] = data["OptimizationJobName"]
    if data.get("ModelSource") is not None:
        import capo_sagemaker.types.optimization_job_model_source

        out["model_source"] = (
            capo_sagemaker.types.optimization_job_model_source._deserialize_aws_json_1_1(
                data["ModelSource"]
            )
        )
    if data.get("OptimizationEnvironment") is not None:
        import capo_sagemaker.types.optimization_job_environment_variables

        out["optimization_environment"] = (
            capo_sagemaker.types.optimization_job_environment_variables._deserialize_aws_json_1_1(
                data["OptimizationEnvironment"]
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
    if data.get("OptimizationConfigs") is not None:
        import capo_sagemaker.types.optimization_configs

        out["optimization_configs"] = (
            capo_sagemaker.types.optimization_configs._deserialize_aws_json_1_1(
                data["OptimizationConfigs"]
            )
        )
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.optimization_job_output_config

        out["output_config"] = (
            capo_sagemaker.types.optimization_job_output_config._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("OptimizationOutput") is not None:
        import capo_sagemaker.types.optimization_output

        out["optimization_output"] = (
            capo_sagemaker.types.optimization_output._deserialize_aws_json_1_1(
                data["OptimizationOutput"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("StoppingCondition") is not None:
        import capo_sagemaker.types.stopping_condition

        out["stopping_condition"] = (
            capo_sagemaker.types.stopping_condition._deserialize_aws_json_1_1(
                data["StoppingCondition"]
            )
        )
    if data.get("VpcConfig") is not None:
        import capo_sagemaker.types.optimization_vpc_config

        out["vpc_config"] = (
            capo_sagemaker.types.optimization_vpc_config._deserialize_aws_json_1_1(
                data["VpcConfig"]
            )
        )
    if data.get("TrainingPlanArns") is not None:
        import capo_sagemaker.types.optimization_job_training_plan_arns

        out["training_plan_arns"] = (
            capo_sagemaker.types.optimization_job_training_plan_arns._deserialize_aws_json_1_1(
                data["TrainingPlanArns"]
            )
        )
    return out
