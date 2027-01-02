"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceExperimentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_experiment_description
    import capo_sagemaker.types.inference_experiment_name
    import capo_sagemaker.types.inference_experiment_schedule
    import capo_sagemaker.types.inference_experiment_status
    import capo_sagemaker.types.inference_experiment_status_reason
    import capo_sagemaker.types.inference_experiment_type
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class InferenceExperimentSummary(TypedDict, closed=True):
    name: NotRequired[
        "capo_sagemaker.types.inference_experiment_name.InferenceExperimentName"
    ]
    """<p>The name of the inference experiment.</p>"""
    type: NotRequired[
        "capo_sagemaker.types.inference_experiment_type.InferenceExperimentType"
    ]
    """<p>The type of the inference experiment.</p>"""
    schedule: NotRequired[
        "capo_sagemaker.types.inference_experiment_schedule.InferenceExperimentSchedule"
    ]
    """<p>The duration for which the inference experiment ran or will run.</p> <p>The maximum duration that you can set for an inference experiment is 30 days.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.inference_experiment_status.InferenceExperimentStatus"
    ]
    """<p>The status of the inference experiment.</p>"""
    status_reason: NotRequired[
        "capo_sagemaker.types.inference_experiment_status_reason.InferenceExperimentStatusReason"
    ]
    """<p>The error message for the inference experiment status result.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.inference_experiment_description.InferenceExperimentDescription"
    ]
    """<p>The description of the inference experiment.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp at which the inference experiment was created.</p>"""
    completion_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp at which the inference experiment was completed.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when you last modified the inference experiment.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p> The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and container images, and manage Amazon SageMaker Inference endpoints for model deployment. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceExperimentSummary:
    out: InferenceExperimentSummary = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Type") is not None:
        import capo_sagemaker.types.inference_experiment_type

        out["type"] = (
            capo_sagemaker.types.inference_experiment_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Schedule") is not None:
        import capo_sagemaker.types.inference_experiment_schedule

        out["schedule"] = (
            capo_sagemaker.types.inference_experiment_schedule._deserialize_aws_json_1_1(
                data["Schedule"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.inference_experiment_status

        out["status"] = (
            capo_sagemaker.types.inference_experiment_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CompletionTime") is not None:
        import capo_sagemaker.types.timestamp

        out["completion_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["CompletionTime"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
