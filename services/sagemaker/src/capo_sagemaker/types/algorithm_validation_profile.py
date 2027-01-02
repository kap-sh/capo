"""Generated from Smithy shape ``com.amazonaws.sagemaker#AlgorithmValidationProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.training_job_definition
    import capo_sagemaker.types.transform_job_definition


class AlgorithmValidationProfile(TypedDict, closed=True):
    profile_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the profile for the algorithm. The name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen).</p>"""
    training_job_definition: NotRequired[
        "capo_sagemaker.types.training_job_definition.TrainingJobDefinition"
    ]
    """<p>The <code>TrainingJobDefinition</code> object that describes the training job that SageMaker runs to validate your algorithm.</p>"""
    transform_job_definition: NotRequired[
        "capo_sagemaker.types.transform_job_definition.TransformJobDefinition"
    ]
    """<p>The <code>TransformJobDefinition</code> object that describes the transform job that SageMaker runs to validate your algorithm.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AlgorithmValidationProfile) -> dict:
    out: dict = {}
    if "profile_name" in value:
        out["ProfileName"] = value["profile_name"]
    if "training_job_definition" in value:
        import capo_sagemaker.types.training_job_definition

        out["TrainingJobDefinition"] = (
            capo_sagemaker.types.training_job_definition._serialize_aws_json_1_1(
                value["training_job_definition"]
            )
        )
    if "transform_job_definition" in value:
        import capo_sagemaker.types.transform_job_definition

        out["TransformJobDefinition"] = (
            capo_sagemaker.types.transform_job_definition._serialize_aws_json_1_1(
                value["transform_job_definition"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AlgorithmValidationProfile:
    out: AlgorithmValidationProfile = {}  # type: ignore[typeddict-item]
    if data.get("ProfileName") is not None:
        out["profile_name"] = data["ProfileName"]
    if data.get("TrainingJobDefinition") is not None:
        import capo_sagemaker.types.training_job_definition

        out["training_job_definition"] = (
            capo_sagemaker.types.training_job_definition._deserialize_aws_json_1_1(
                data["TrainingJobDefinition"]
            )
        )
    if data.get("TransformJobDefinition") is not None:
        import capo_sagemaker.types.transform_job_definition

        out["transform_job_definition"] = (
            capo_sagemaker.types.transform_job_definition._deserialize_aws_json_1_1(
                data["TransformJobDefinition"]
            )
        )
    return out
