"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.environment_parameters
    import capo_sagemaker.types.inference_specification_name
    import capo_sagemaker.types.recommendation_job_compilation_job_name


class ModelConfiguration(TypedDict, closed=True):
    inference_specification_name: NotRequired[
        "capo_sagemaker.types.inference_specification_name.InferenceSpecificationName"
    ]
    """<p>The inference specification name in the model package version.</p>"""
    environment_parameters: NotRequired[
        "capo_sagemaker.types.environment_parameters.EnvironmentParameters"
    ]
    """<p>Defines the environment parameters that includes key, value types, and values.</p>"""
    compilation_job_name: NotRequired[
        "capo_sagemaker.types.recommendation_job_compilation_job_name.RecommendationJobCompilationJobName"
    ]
    """<p>The name of the compilation job used to create the recommended model artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelConfiguration:
    out: ModelConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("InferenceSpecificationName") is not None:
        out["inference_specification_name"] = data["InferenceSpecificationName"]
    if data.get("EnvironmentParameters") is not None:
        import capo_sagemaker.types.environment_parameters

        out["environment_parameters"] = (
            capo_sagemaker.types.environment_parameters._deserialize_aws_json_1_1(
                data["EnvironmentParameters"]
            )
        )
    if data.get("CompilationJobName") is not None:
        out["compilation_job_name"] = data["CompilationJobName"]
    return out
