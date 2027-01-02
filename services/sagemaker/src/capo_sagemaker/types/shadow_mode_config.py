"""Generated from Smithy shape ``com.amazonaws.sagemaker#ShadowModeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_variant_name
    import capo_sagemaker.types.shadow_model_variant_config_list


class ShadowModeConfig(TypedDict, closed=True):
    source_model_variant_name: NotRequired[
        "capo_sagemaker.types.model_variant_name.ModelVariantName"
    ]
    """<p> The name of the production variant, which takes all the inference requests. </p>"""
    shadow_model_variants: NotRequired[
        "capo_sagemaker.types.shadow_model_variant_config_list.ShadowModelVariantConfigList"
    ]
    """<p>List of shadow variant configurations.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ShadowModeConfig) -> dict:
    out: dict = {}
    if "source_model_variant_name" in value:
        out["SourceModelVariantName"] = value["source_model_variant_name"]
    if "shadow_model_variants" in value:
        import capo_sagemaker.types.shadow_model_variant_config_list

        out["ShadowModelVariants"] = (
            capo_sagemaker.types.shadow_model_variant_config_list._serialize_aws_json_1_1(
                value["shadow_model_variants"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ShadowModeConfig:
    out: ShadowModeConfig = {}  # type: ignore[typeddict-item]
    if data.get("SourceModelVariantName") is not None:
        out["source_model_variant_name"] = data["SourceModelVariantName"]
    if data.get("ShadowModelVariants") is not None:
        import capo_sagemaker.types.shadow_model_variant_config_list

        out["shadow_model_variants"] = (
            capo_sagemaker.types.shadow_model_variant_config_list._deserialize_aws_json_1_1(
                data["ShadowModelVariants"]
            )
        )
    return out
