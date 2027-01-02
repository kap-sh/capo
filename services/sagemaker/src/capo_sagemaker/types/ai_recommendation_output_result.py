"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIRecommendationOutputResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_mlflow_config
    import capo_sagemaker.types.ai_resource_identifier
    import capo_sagemaker.types.s3_uri


class AIRecommendationOutputResult(TypedDict, closed=True):
    s3_output_location: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 URI where the recommendation job writes its output results.</p>"""
    model_package_group_identifier: NotRequired[
        "capo_sagemaker.types.ai_resource_identifier.AIResourceIdentifier"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the model package group where deployment-ready model packages are registered.</p>"""
    mlflow_config: NotRequired["capo_sagemaker.types.ai_mlflow_config.AIMlflowConfig"]
    """<p>The MLflow tracking configuration for the job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AIRecommendationOutputResult:
    out: AIRecommendationOutputResult = {}  # type: ignore[typeddict-item]
    if data.get("S3OutputLocation") is not None:
        out["s3_output_location"] = data["S3OutputLocation"]
    if data.get("ModelPackageGroupIdentifier") is not None:
        out["model_package_group_identifier"] = data["ModelPackageGroupIdentifier"]
    if data.get("MlflowConfig") is not None:
        import capo_sagemaker.types.ai_mlflow_config

        out["mlflow_config"] = (
            capo_sagemaker.types.ai_mlflow_config._deserialize_aws_json_1_1(
                data["MlflowConfig"]
            )
        )
    return out
