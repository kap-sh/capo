"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingJobStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_job_arn


class TrainingJobStepMetadata(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.training_job_arn.TrainingJobArn"]
    """<p>The Amazon Resource Name (ARN) of the training job that was run by this step execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingJobStepMetadata:
    out: TrainingJobStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
