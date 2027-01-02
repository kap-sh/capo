"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelCardVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_version_summary

ModelCardVersionSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_card_version_summary.ModelCardVersionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelCardVersionSummaryList:
    import capo_sagemaker.types.model_card_version_summary

    out: ModelCardVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_card_version_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
