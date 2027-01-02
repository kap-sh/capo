"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_summary

ModelCardSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_card_summary.ModelCardSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelCardSummaryList:
    import capo_sagemaker.types.model_card_summary

    out: ModelCardSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_card_summary._deserialize_aws_json_1_1(item)
        )
    return out
