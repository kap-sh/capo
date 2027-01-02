"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateInferenceComponentRuntimeConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_name
    import capo_sagemaker.types.inference_component_runtime_config


class UpdateInferenceComponentRuntimeConfigInput(TypedDict, closed=True):
    inference_component_name: NotRequired[
        "capo_sagemaker.types.inference_component_name.InferenceComponentName"
    ]
    """<p>The name of the inference component to update.</p>"""
    desired_runtime_config: NotRequired[
        "capo_sagemaker.types.inference_component_runtime_config.InferenceComponentRuntimeConfig"
    ]
    """<p>Runtime settings for a model that is deployed with an inference component.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateInferenceComponentRuntimeConfigInput) -> dict:
    out: dict = {}
    if "inference_component_name" in value:
        out["InferenceComponentName"] = value["inference_component_name"]
    if "desired_runtime_config" in value:
        import capo_sagemaker.types.inference_component_runtime_config

        out["DesiredRuntimeConfig"] = (
            capo_sagemaker.types.inference_component_runtime_config._serialize_aws_json_1_1(
                value["desired_runtime_config"]
            )
        )
    return out
