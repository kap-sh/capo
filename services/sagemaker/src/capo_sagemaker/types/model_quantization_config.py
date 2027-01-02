"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelQuantizationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_container_image
    import capo_sagemaker.types.optimization_job_environment_variables


class ModelQuantizationConfig(TypedDict, closed=True):
    image: NotRequired[
        "capo_sagemaker.types.optimization_container_image.OptimizationContainerImage"
    ]
    """<p>The URI of an LMI DLC in Amazon ECR. SageMaker uses this image to run the optimization.</p>"""
    override_environment: NotRequired[
        "capo_sagemaker.types.optimization_job_environment_variables.OptimizationJobEnvironmentVariables"
    ]
    """<p>Environment variables that override the default ones in the model container.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelQuantizationConfig) -> dict:
    out: dict = {}
    if "image" in value:
        out["Image"] = value["image"]
    if "override_environment" in value:
        import capo_sagemaker.types.optimization_job_environment_variables

        out["OverrideEnvironment"] = (
            capo_sagemaker.types.optimization_job_environment_variables._serialize_aws_json_1_1(
                value["override_environment"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelQuantizationConfig:
    out: ModelQuantizationConfig = {}  # type: ignore[typeddict-item]
    if data.get("Image") is not None:
        out["image"] = data["Image"]
    if data.get("OverrideEnvironment") is not None:
        import capo_sagemaker.types.optimization_job_environment_variables

        out["override_environment"] = (
            capo_sagemaker.types.optimization_job_environment_variables._deserialize_aws_json_1_1(
                data["OverrideEnvironment"]
            )
        )
    return out
