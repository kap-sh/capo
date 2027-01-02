"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProcessingJob``."""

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
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_job_arn


class ProcessingJob(TypedDict, closed=True):
    processing_inputs: NotRequired[
        "capo_sagemaker.types.processing_inputs.ProcessingInputs"
    ]
    """<p>List of input configurations for the processing job.</p>"""
    processing_output_config: NotRequired[
        "capo_sagemaker.types.processing_output_config.ProcessingOutputConfig"
    ]
    processing_job_name: NotRequired[
        "capo_sagemaker.types.processing_job_name.ProcessingJobName"
    ]
    """<p>The name of the processing job.</p>"""
    processing_resources: NotRequired[
        "capo_sagemaker.types.processing_resources.ProcessingResources"
    ]
    stopping_condition: NotRequired[
        "capo_sagemaker.types.processing_stopping_condition.ProcessingStoppingCondition"
    ]
    app_specification: NotRequired[
        "capo_sagemaker.types.app_specification.AppSpecification"
    ]
    environment: NotRequired[
        "capo_sagemaker.types.processing_environment_map.ProcessingEnvironmentMap"
    ]
    """<p>Sets the environment variables in the Docker container.</p>"""
    network_config: NotRequired["capo_sagemaker.types.network_config.NetworkConfig"]
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The ARN of the role used to create the processing job.</p>"""
    experiment_config: NotRequired[
        "capo_sagemaker.types.experiment_config.ExperimentConfig"
    ]
    processing_job_arn: NotRequired[
        "capo_sagemaker.types.processing_job_arn.ProcessingJobArn"
    ]
    """<p>The ARN of the processing job.</p>"""
    processing_job_status: NotRequired[
        "capo_sagemaker.types.processing_job_status.ProcessingJobStatus"
    ]
    """<p>The status of the processing job.</p>"""
    exit_message: NotRequired["capo_sagemaker.types.exit_message.ExitMessage"]
    """<p>A string, up to one KB in size, that contains metadata from the processing container when the processing job exits.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>A string, up to one KB in size, that contains the reason a processing job failed, if it failed.</p>"""
    processing_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the processing job ended.</p>"""
    processing_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the processing job started.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time the processing job was last modified.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time the processing job was created.</p>"""
    monitoring_schedule_arn: NotRequired[
        "capo_sagemaker.types.monitoring_schedule_arn.MonitoringScheduleArn"
    ]
    """<p>The ARN of a monitoring schedule for an endpoint associated with this processing job.</p>"""
    auto_ml_job_arn: NotRequired["capo_sagemaker.types.auto_ml_job_arn.AutoMLJobArn"]
    """<p>The Amazon Resource Name (ARN) of the AutoML job associated with this processing job.</p>"""
    training_job_arn: NotRequired[
        "capo_sagemaker.types.training_job_arn.TrainingJobArn"
    ]
    """<p>The ARN of the training job associated with this processing job.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>An array of key-value pairs. For more information, see <a href="https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL">Using Cost Allocation Tags</a> in the <i>Amazon Web Services Billing and Cost Management User Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProcessingJob:
    out: ProcessingJob = {}  # type: ignore[typeddict-item]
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
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
