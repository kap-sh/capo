"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_summary

ModelPackageSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_package_summary.ModelPackageSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelPackageSummaryList:
    import capo_sagemaker.types.model_package_summary

    out: ModelPackageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_package_summary._deserialize_aws_json_1_1(item)
        )
    return out
