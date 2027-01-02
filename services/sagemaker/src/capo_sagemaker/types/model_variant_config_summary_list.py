"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelVariantConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_variant_config_summary

ModelVariantConfigSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_variant_config_summary.ModelVariantConfigSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelVariantConfigSummaryList:
    import capo_sagemaker.types.model_variant_config_summary

    out: ModelVariantConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_variant_config_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
