"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.production_variant_summary

ProductionVariantSummaryList: TypeAlias = list[
    "capo_sagemaker.types.production_variant_summary.ProductionVariantSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProductionVariantSummaryList:
    import capo_sagemaker.types.production_variant_summary

    out: ProductionVariantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.production_variant_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
