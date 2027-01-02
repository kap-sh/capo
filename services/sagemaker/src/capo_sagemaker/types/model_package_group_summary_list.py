"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_group_summary

ModelPackageGroupSummaryList: TypeAlias = list[
    "capo_sagemaker.types.model_package_group_summary.ModelPackageGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelPackageGroupSummaryList:
    import capo_sagemaker.types.model_package_group_summary

    out: ModelPackageGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_package_group_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
