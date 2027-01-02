"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateInferenceComponentRuntimeConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_arn


class UpdateInferenceComponentRuntimeConfigOutput(TypedDict, closed=True):
    inference_component_arn: NotRequired[
        "capo_sagemaker.types.inference_component_arn.InferenceComponentArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the inference component.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> UpdateInferenceComponentRuntimeConfigOutput:
    out: UpdateInferenceComponentRuntimeConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("InferenceComponentArn") is not None:
        out["inference_component_arn"] = data["InferenceComponentArn"]
    return out
