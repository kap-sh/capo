"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelVariantConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_infrastructure_config
    import capo_sagemaker.types.model_name
    import capo_sagemaker.types.model_variant_name


class ModelVariantConfig(TypedDict, closed=True):
    model_name: NotRequired["capo_sagemaker.types.model_name.ModelName"]
    """<p>The name of the Amazon SageMaker Model entity.</p>"""
    variant_name: NotRequired[
        "capo_sagemaker.types.model_variant_name.ModelVariantName"
    ]
    """<p>The name of the variant.</p>"""
    infrastructure_config: NotRequired[
        "capo_sagemaker.types.model_infrastructure_config.ModelInfrastructureConfig"
    ]
    """<p>The configuration for the infrastructure that the model will be deployed to.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelVariantConfig) -> dict:
    out: dict = {}
    if "model_name" in value:
        out["ModelName"] = value["model_name"]
    if "variant_name" in value:
        out["VariantName"] = value["variant_name"]
    if "infrastructure_config" in value:
        import capo_sagemaker.types.model_infrastructure_config

        out["InfrastructureConfig"] = (
            capo_sagemaker.types.model_infrastructure_config._serialize_aws_json_1_1(
                value["infrastructure_config"]
            )
        )
    return out
