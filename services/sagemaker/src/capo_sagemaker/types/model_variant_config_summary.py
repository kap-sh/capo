"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelVariantConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_infrastructure_config
    import capo_sagemaker.types.model_name
    import capo_sagemaker.types.model_variant_name
    import capo_sagemaker.types.model_variant_status


class ModelVariantConfigSummary(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.model_name.ModelName"]
    """<p>The name of the Amazon SageMaker Model entity.</p>"""
    variant_name: NotRequired[
        "capo_sagemaker.types.model_variant_name.ModelVariantName"
    ]
    """<p>The name of the variant.</p>"""
    infrastructure_config: NotRequired[
        "capo_sagemaker.types.model_infrastructure_config.ModelInfrastructureConfig"
    ]
    """<p>The configuration of the infrastructure that the model has been deployed to.</p>"""
    status: NotRequired["capo_sagemaker.types.model_variant_status.ModelVariantStatus"]
    """<p>The status of deployment for the model variant on the hosted inference endpoint.</p> <ul> <li> <p> <code>Creating</code> - Amazon SageMaker is preparing the model variant on the hosted inference endpoint. </p> </li> <li> <p> <code>InService</code> - The model variant is running on the hosted inference endpoint. </p> </li> <li> <p> <code>Updating</code> - Amazon SageMaker is updating the model variant on the hosted inference endpoint. </p> </li> <li> <p> <code>Deleting</code> - Amazon SageMaker is deleting the model variant on the hosted inference endpoint. </p> </li> <li> <p> <code>Deleted</code> - The model variant has been deleted on the hosted inference endpoint. This can only happen after stopping the experiment. </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelVariantConfigSummary:
    out: ModelVariantConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("VariantName") is not None:
        out["variant_name"] = data["VariantName"]
    if data.get("InfrastructureConfig") is not None:
        import capo_sagemaker.types.model_infrastructure_config

        out["infrastructure_config"] = (
            capo_sagemaker.types.model_infrastructure_config._deserialize_aws_json_1_1(
                data["InfrastructureConfig"]
            )
        )
    if data.get("Status") is not None:
        import capo_sagemaker.types.model_variant_status

        out["status"] = (
            capo_sagemaker.types.model_variant_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
