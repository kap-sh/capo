"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeProcessingJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.app_specification
    import capo_sagemaker.types.auto_ml_job_arn
    import capo_sagemaker.types.exit_message
    import capo_sagemaker.types.experiment_config
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.monitoring_schedule_arn
    import capo_sagemaker.types.network_config
    import capo_sagemaker.types.processing_environment_map
    import capo_sagemaker.types.processing_inputs
    import capo_sagemaker.types.processing_job_arn
    import capo_sagemaker.types.processing_job_name
    import capo_sagemaker.types.processing_job_status
    import capo_sagemaker.types.processing_output_config
    import capo_sagemaker.types.processing_resources
    import capo_sagemaker.types.processing_stopping_condition
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_job_arn


class DescribeProcessingJobResponse(TypedDict, closed=True):
    processing_inputs: NotRequired[
        "capo_sagemaker.types.processing_inputs.ProcessingInputs"
    ]
    """<p>The inputs for a processing job.</p>"""
    processing_output_config: NotRequired[
        "capo_sagemaker.types.processing_output_config.ProcessingOutputConfig"
    ]
    """<p>Output configuration for the processing job.</p>"""
    processing_job_name: NotRequired[
        "capo_sagemaker.types.processing_job_name.ProcessingJobName"
    ]
    """<p>The name of the processing job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account.</p>"""
    processing_resources: NotRequired[
        "capo_sagemaker.types.processing_resources.ProcessingResources"
    ]
    """<p>Identifies the resources, ML compute instances, and ML storage volumes to deploy for a processing job. In distributed training, you specify more than one instance.</p>"""
    stopping_condition: NotRequired[
        "capo_sagemaker.types.processing_stopping_condition.ProcessingStoppingCondition"
    ]
    """<p>The time limit for how long the processing job is allowed to run.</p>"""
    app_specification: NotRequired[
        "capo_sagemaker.types.app_specification.AppSpecification"
    ]
    """<p>Configures the processing job to run a specified container image.</p>"""
    environment: NotRequired[
        "capo_sagemaker.types.processing_environment_map.ProcessingEnvironmentMap"
    ]
    """<p>The environment variables set in the Docker container.</p>"""
    network_config: NotRequired["capo_sagemaker.types.network_config.NetworkConfig"]
    """<p>Networking options for a processing job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker can assume to perform tasks on your behalf.</p>"""
    experiment_config: NotRequired[
        "capo_sagemaker.types.experiment_config.ExperimentConfig"
    ]
    """<p>The configuration information used to create an experiment.</p>"""
    processing_job_arn: NotRequired[
        "capo_sagemaker.types.processing_job_arn.ProcessingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the processing job.</p>"""
    processing_job_status: NotRequired[
        "capo_sagemaker.types.processing_job_status.ProcessingJobStatus"
    ]
    """<p>Provides the status of a processing job.</p>"""
    exit_message: NotRequired["capo_sagemaker.types.exit_message.ExitMessage"]
    """<p>An optional string, up to one KB in size, that contains metadata from the processing container when the processing job exits.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>A string, up to one KB in size, that contains the reason a processing job failed, if it failed.</p>"""
    processing_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the processing job completed.</p>"""
    processing_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the processing job started.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the processing job was last modified.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time at which the processing job was created.</p>"""
    monitoring_schedule_arn: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_arn.MonitoringScheduleArn"
    ]
    """<p>The ARN of a monitoring schedule for an endpoint associated with this processing job.</p>"""
    auto_ml_job_arn: NotRequired["capo_sagemaker.types.auto_ml_job_arn.AutoMLJobArn"]
    """<p>The ARN of an AutoML job associated with this processing job.</p>"""
    training_job_arn: NotRequired[
        "capo_sagemaker.types.training_job_arn.TrainingJobArn"
    ]
    """<p>The ARN of a training job associated with this processing job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeProcessingJobResponse:
    out: DescribeProcessingJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProcessingInputs") is not None:
        import capo_sagemaker.types.processing_inputs

        out["processing_inputs"] = (
            capo_sagemaker.types.processing_inputs._deserialize_aws_json_1_1(
                data["ProcessingInputs"]
            )
        )
    if data.get("ProcessingOutputConfig") is not None:
        import capo_sagemaker.types.processing_output_config

        out["processing_output_config"] = (
            capo_sagemaker.types.processing_output_config._deserialize_aws_json_1_1(
                data["ProcessingOutputConfig"]
            )
        )
    if data.get("ProcessingJobName") is not None:
        out["processing_job_name"] = data["ProcessingJobName"]
    if data.get("ProcessingResources") is not None:
        import capo_sagemaker.types.processing_resources

        out["processing_resources"] = (
            capo_sagemaker.types.processing_resources._deserialize_aws_json_1_1(
                data["ProcessingResources"]
            )
        )
    if data.get("StoppingCondition") is not None:
        import capo_sagemaker.types.processing_stopping_condition

        out["stopping_condition"] = (
            capo_sagemaker.types.processing_stopping_condition._deserialize_aws_json_1_1(
                data["StoppingCondition"]
            )
        )
    if data.get("AppSpecification") is not None:
        import capo_sagemaker.types.app_specification

        out["app_specification"] = (
            capo_sagemaker.types.app_specification._deserialize_aws_json_1_1(
                data["AppSpecification"]
            )
        )
    if data.get("Environment") is not None:
        import capo_sagemaker.types.processing_environment_map

        out["environment"] = (
            capo_sagemaker.types.processing_environment_map._deserialize_aws_json_1_1(
                data["Environment"]
            )
        )
    if data.get("NetworkConfig") is not None:
        import capo_sagemaker.types.network_config

        out["network_config"] = (
            capo_sagemaker.types.network_config._deserialize_aws_json_1_1(
                data["NetworkConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("ExperimentConfig") is not None:
        import capo_sagemaker.types.experiment_config

        out["experiment_config"] = (
            capo_sagemaker.types.experiment_config._deserialize_aws_json_1_1(
                data["ExperimentConfig"]
            )
        )
    if data.get("ProcessingJobArn") is not None:
        out["processing_job_arn"] = data["ProcessingJobArn"]
    if data.get("ProcessingJobStatus") is not None:
        import capo_sagemaker.types.processing_job_status

        out["processing_job_status"] = (
            capo_sagemaker.types.processing_job_status._deserialize_aws_json_1_1(
                data["ProcessingJobStatus"]
            )
        )
    if data.get("ExitMessage") is not None:
        out["exit_message"] = data["ExitMessage"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("ProcessingEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["processing_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ProcessingEndTime"]
            )
        )
    if data.get("ProcessingStartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["processing_start_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ProcessingStartTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("MonitoringScheduleArn") is not None:
        out["monitoring_schedule_arn"] = data["MonitoringScheduleArn"]
    if data.get("AutoMLJobArn") is not None:
        out["auto_ml_job_arn"] = data["AutoMLJobArn"]
    if data.get("TrainingJobArn") is not None:
        out["training_job_arn"] = data["TrainingJobArn"]
    return out
