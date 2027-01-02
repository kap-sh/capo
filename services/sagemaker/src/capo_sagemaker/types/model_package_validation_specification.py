"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageValidationSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_validation_profiles
    import capo_sagemaker.types.role_arn


class ModelPackageValidationSpecification(TypedDict, closed=True):
    validation_role: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The IAM roles to be used for the validation of the model package.</p>"""
    validation_profiles: NotRequired[
        "capo_sagemaker.types.model_package_validation_profiles.ModelPackageValidationProfiles"
    ]
    """<p>An array of <code>ModelPackageValidationProfile</code> objects, each of which specifies a batch transform job that SageMaker runs to validate your model package.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelPackageValidationSpecification) -> dict:
    out: dict = {}
    if "validation_role" in value:
        out["ValidationRole"] = value["validation_role"]
    if "validation_profiles" in value:
        import capo_sagemaker.types.model_package_validation_profiles

        out["ValidationProfiles"] = (
            capo_sagemaker.types.model_package_validation_profiles._serialize_aws_json_1_1(
                value["validation_profiles"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelPackageValidationSpecification:
    out: ModelPackageValidationSpecification = {}  # type: ignore[typeddict-item]
    if data.get("ValidationRole") is not None:
        out["validation_role"] = data["ValidationRole"]
    if data.get("ValidationProfiles") is not None:
        import capo_sagemaker.types.model_package_validation_profiles

        out["validation_profiles"] = (
            capo_sagemaker.types.model_package_validation_profiles._deserialize_aws_json_1_1(
                data["ValidationProfiles"]
            )
        )
    return out
