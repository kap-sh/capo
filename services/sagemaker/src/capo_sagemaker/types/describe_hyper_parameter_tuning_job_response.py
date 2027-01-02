"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHyperParameterTuningJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.autotune
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.hyper_parameter_training_job_definition
    import capo_sagemaker.types.hyper_parameter_training_job_definitions
    import capo_sagemaker.types.hyper_parameter_training_job_summary
    import capo_sagemaker.types.hyper_parameter_tuning_job_arn
    import capo_sagemaker.types.hyper_parameter_tuning_job_completion_details
    import capo_sagemaker.types.hyper_parameter_tuning_job_config
    import capo_sagemaker.types.hyper_parameter_tuning_job_consumed_resources
    import capo_sagemaker.types.hyper_parameter_tuning_job_name
    import capo_sagemaker.types.hyper_parameter_tuning_job_status
    import capo_sagemaker.types.hyper_parameter_tuning_job_warm_start_config
    import capo_sagemaker.types.objective_status_counters
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_job_status_counters


class DescribeHyperParameterTuningJobResponse(TypedDict, closed=True):
    hyper_parameter_tuning_job_name: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_name.HyperParameterTuningJobName"
    ]
    """<p>The name of the hyperparameter tuning job.</p>"""
    hyper_parameter_tuning_job_arn: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_arn.HyperParameterTuningJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the tuning job.</p>"""
    hyper_parameter_tuning_job_config: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_config.HyperParameterTuningJobConfig"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobConfig.html">HyperParameterTuningJobConfig</a> object that specifies the configuration of the tuning job.</p>"""
    training_job_definition: NotRequired[
        "capo_sagemaker.types.hyper_parameter_training_job_definition.HyperParameterTrainingJobDefinition"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html">HyperParameterTrainingJobDefinition</a> object that specifies the definition of the training jobs that this tuning job launches.</p>"""
    training_job_definitions: NotRequired[
        "capo_sagemaker.types.hyper_parameter_training_job_definitions.HyperParameterTrainingJobDefinitions"
    ]
    """<p>A list of the <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html">HyperParameterTrainingJobDefinition</a> objects launched for this tuning job.</p>"""
    hyper_parameter_tuning_job_status: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_status.HyperParameterTuningJobStatus"
    ]
    """<p>The status of the tuning job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the tuning job started.</p>"""
    hyper_parameter_tuning_end_time: NotRequired[
        "capo_sagemaker.types.timestamp.Timestamp"
    ]
    """<p>The date and time that the tuning job ended.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time that the status of the tuning job was modified. </p>"""
    training_job_status_counters: NotRequired[
        "capo_sagemaker.types.training_job_status_counters.TrainingJobStatusCounters"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobStatusCounters.html">TrainingJobStatusCounters</a> object that specifies the number of training jobs, categorized by status, that this tuning job launched.</p>"""
    objective_status_counters: NotRequired[
        "capo_sagemaker.types.objective_status_counters.ObjectiveStatusCounters"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ObjectiveStatusCounters.html">ObjectiveStatusCounters</a> object that specifies the number of training jobs, categorized by the status of their final objective metric, that this tuning job launched.</p>"""
    best_training_job: NotRequired[
        "capo_sagemaker.types.hyper_parameter_training_job_summary.HyperParameterTrainingJobSummary"
    ]
    """<p>A <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html">TrainingJobSummary</a> object that describes the training job that completed with the best current <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTuningJobObjective.html">HyperParameterTuningJobObjective</a>.</p>"""
    overall_best_training_job: NotRequired[
        "capo_sagemaker.types.hyper_parameter_training_job_summary.HyperParameterTrainingJobSummary"
    ]
    """<p>If the hyperparameter tuning job is an warm start tuning job with a <code>WarmStartType</code> of <code>IDENTICAL_DATA_AND_ALGORITHM</code>, this is the <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_TrainingJobSummary.html">TrainingJobSummary</a> for the training job with the best objective metric value of all training jobs launched by this tuning job and all parent jobs specified for the warm start tuning job.</p>"""
    warm_start_config: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_warm_start_config.HyperParameterTuningJobWarmStartConfig"
    ]
    """<p>The configuration for starting the hyperparameter parameter tuning job using one or more previous tuning jobs as a starting point. The results of previous tuning jobs are used to inform which combinations of hyperparameters to search over in the new tuning job.</p>"""
    autotune: NotRequired["capo_sagemaker.types.autotune.Autotune"]
    """<p>A flag to indicate if autotune is enabled for the hyperparameter tuning job.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the tuning job failed, the reason it failed.</p>"""
    tuning_job_completion_details: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_completion_details.HyperParameterTuningJobCompletionDetails"
    ]
    """<p>Tuning job completion information returned as the response from a hyperparameter tuning job. This information tells if your tuning job has or has not converged. It also includes the number of training jobs that have not improved model performance as evaluated against the objective function.</p>"""
    consumed_resources: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_consumed_resources.HyperParameterTuningJobConsumedResources"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHyperParameterTuningJobResponse:
    out: DescribeHyperParameterTuningJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("HyperParameterTuningJobName") is not None:
        out["hyper_parameter_tuning_job_name"] = data["HyperParameterTuningJobName"]
    if data.get("HyperParameterTuningJobArn") is not None:
        out["hyper_parameter_tuning_job_arn"] = data["HyperParameterTuningJobArn"]
    if data.get("HyperParameterTuningJobConfig") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_config

        out["hyper_parameter_tuning_job_config"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_config._deserialize_aws_json_1_1(
                data["HyperParameterTuningJobConfig"]
            )
        )
    if data.get("TrainingJobDefinition") is not None:
        import capo_sagemaker.types.hyper_parameter_training_job_definition

        out["training_job_definition"] = (
            capo_sagemaker.types.hyper_parameter_training_job_definition._deserialize_aws_json_1_1(
                data["TrainingJobDefinition"]
            )
        )
    if data.get("TrainingJobDefinitions") is not None:
        import capo_sagemaker.types.hyper_parameter_training_job_definitions

        out["training_job_definitions"] = (
            capo_sagemaker.types.hyper_parameter_training_job_definitions._deserialize_aws_json_1_1(
                data["TrainingJobDefinitions"]
            )
        )
    if data.get("HyperParameterTuningJobStatus") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_status

        out["hyper_parameter_tuning_job_status"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_status._deserialize_aws_json_1_1(
                data["HyperParameterTuningJobStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("HyperParameterTuningEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["hyper_parameter_tuning_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["HyperParameterTuningEndTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("TrainingJobStatusCounters") is not None:
        import capo_sagemaker.types.training_job_status_counters

        out["training_job_status_counters"] = (
            capo_sagemaker.types.training_job_status_counters._deserialize_aws_json_1_1(
                data["TrainingJobStatusCounters"]
            )
        )
    if data.get("ObjectiveStatusCounters") is not None:
        import capo_sagemaker.types.objective_status_counters

        out["objective_status_counters"] = (
            capo_sagemaker.types.objective_status_counters._deserialize_aws_json_1_1(
                data["ObjectiveStatusCounters"]
            )
        )
    if data.get("BestTrainingJob") is not None:
        import capo_sagemaker.types.hyper_parameter_training_job_summary

        out["best_training_job"] = (
            capo_sagemaker.types.hyper_parameter_training_job_summary._deserialize_aws_json_1_1(
                data["BestTrainingJob"]
            )
        )
    if data.get("OverallBestTrainingJob") is not None:
        import capo_sagemaker.types.hyper_parameter_training_job_summary

        out["overall_best_training_job"] = (
            capo_sagemaker.types.hyper_parameter_training_job_summary._deserialize_aws_json_1_1(
                data["OverallBestTrainingJob"]
            )
        )
    if data.get("WarmStartConfig") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_warm_start_config

        out["warm_start_config"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_warm_start_config._deserialize_aws_json_1_1(
                data["WarmStartConfig"]
            )
        )
    if data.get("Autotune") is not None:
        import capo_sagemaker.types.autotune

        out["autotune"] = capo_sagemaker.types.autotune._deserialize_aws_json_1_1(
            data["Autotune"]
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("TuningJobCompletionDetails") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_completion_details

        out["tuning_job_completion_details"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_completion_details._deserialize_aws_json_1_1(
                data["TuningJobCompletionDetails"]
            )
        )
    if data.get("ConsumedResources") is not None:
        import capo_sagemaker.types.hyper_parameter_tuning_job_consumed_resources

        out["consumed_resources"] = (
            capo_sagemaker.types.hyper_parameter_tuning_job_consumed_resources._deserialize_aws_json_1_1(
                data["ConsumedResources"]
            )
        )
    return out
