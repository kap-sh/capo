"""Generated from Smithy shape ``com.amazonaws.sagemaker#PendingProductionVariantSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.pending_production_variant_summary

PendingProductionVariantSummaryList: TypeAlias = list[
    "capo_sagemaker.types.pending_production_variant_summary.PendingProductionVariantSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PendingProductionVariantSummaryList:
    import capo_sagemaker.types.pending_production_variant_summary

    out: PendingProductionVariantSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.pending_production_variant_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
