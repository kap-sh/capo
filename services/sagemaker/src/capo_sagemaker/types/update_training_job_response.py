"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateTrainingJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_job_arn


class UpdateTrainingJobResponse(TypedDict, closed=True):
    training_job_arn: NotRequired[
        "capo_sagemaker.types.training_job_arn.TrainingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the training job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateTrainingJobResponse:
    out: UpdateTrainingJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingJobArn") is not None:
        out["training_job_arn"] = data["TrainingJobArn"]
    return out
