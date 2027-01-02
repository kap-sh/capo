"""Generated from Smithy shape ``com.amazonaws.sagemaker#StartInferenceExperimentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_experiment_arn


class StartInferenceExperimentResponse(TypedDict, closed=True):
    inference_experiment_arn: NotRequired[
        "capo_sagemaker.types.inference_experiment_arn.InferenceExperimentArn"
    ]
    """<p>The ARN of the started inference experiment to start.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartInferenceExperimentResponse:
    out: StartInferenceExperimentResponse = {}  # type: ignore[typeddict-item]
    if data.get("InferenceExperimentArn") is not None:
        out["inference_experiment_arn"] = data["InferenceExperimentArn"]
    return out
