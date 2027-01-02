"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_container_image


class OptimizationOutput(TypedDict, closed=True):
    recommended_inference_image: NotRequired[
        "capo_sagemaker.types.optimization_container_image.OptimizationContainerImage"
    ]
    """<p>The image that SageMaker recommends that you use to host the optimized model that you created with an optimization job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OptimizationOutput:
    out: OptimizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("RecommendedInferenceImage") is not None:
        out["recommended_inference_image"] = data["RecommendedInferenceImage"]
    return out
