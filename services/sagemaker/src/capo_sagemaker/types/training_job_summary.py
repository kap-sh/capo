"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.secondary_status
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_job_arn
    import capo_sagemaker.types.training_job_name
    import capo_sagemaker.types.training_job_status
    import capo_sagemaker.types.training_plan_arn
    import capo_sagemaker.types.warm_pool_status


class TrainingJobSummary(TypedDict, closed=True):
    training_job_name: NotRequired[
        "capo_sagemaker.types.training_job_name.TrainingJobName"
    ]
    """<p>The name of the training job that you want a summary for.</p>"""
    training_job_arn: NotRequired[
        "capo_sagemaker.types.training_job_arn.TrainingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the training job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the training job was created.</p>"""
    training_end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that shows when the training job ended. This field is set only if the training job has one of the terminal statuses (<code>Completed</code>, <code>Failed</code>, or <code>Stopped</code>). </p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p> Timestamp when the training job was last modified. </p>"""
    training_job_status: NotRequired[
        "capo_sagemaker.types.training_job_status.TrainingJobStatus"
    ]
    """<p>The status of the training job.</p>"""
    secondary_status: NotRequired[
        "capo_sagemaker.types.secondary_status.SecondaryStatus"
    ]
    """<p>The secondary status of the training job.</p>"""
    warm_pool_status: NotRequired[
        "capo_sagemaker.types.warm_pool_status.WarmPoolStatus"
    ]
    """<p>The status of the warm pool associated with the training job.</p>"""
    training_plan_arn: NotRequired[
        "capo_sagemaker.types.training_plan_arn.TrainingPlanArn"
    ]
    """<p>The Amazon Resource Name (ARN); of the training plan associated with this training job.</p> <p>For more information about how to reserve GPU capacity for your SageMaker HyperPod clusters using Amazon SageMaker Training Plan, see <code> <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrainingPlan.html">CreateTrainingPlan</a> </code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingJobSummary:
    out: TrainingJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("TrainingJobName") is not None:
        out["training_job_name"] = data["TrainingJobName"]
    if data.get("TrainingJobArn") is not None:
        out["training_job_arn"] = data["TrainingJobArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("TrainingEndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["training_end_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["TrainingEndTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("TrainingJobStatus") is not None:
        import capo_sagemaker.types.training_job_status

        out["training_job_status"] = (
            capo_sagemaker.types.training_job_status._deserialize_aws_json_1_1(
                data["TrainingJobStatus"]
            )
        )
    if data.get("SecondaryStatus") is not None:
        import capo_sagemaker.types.secondary_status

        out["secondary_status"] = (
            capo_sagemaker.types.secondary_status._deserialize_aws_json_1_1(
                data["SecondaryStatus"]
            )
        )
    if data.get("WarmPoolStatus") is not None:
        import capo_sagemaker.types.warm_pool_status

        out["warm_pool_status"] = (
            capo_sagemaker.types.warm_pool_status._deserialize_aws_json_1_1(
                data["WarmPoolStatus"]
            )
        )
    if data.get("TrainingPlanArn") is not None:
        out["training_plan_arn"] = data["TrainingPlanArn"]
    return out
