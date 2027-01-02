"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageStatusItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_status_item

ModelPackageStatusItemList: TypeAlias = list[
    "capo_sagemaker.types.model_package_status_item.ModelPackageStatusItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ModelPackageStatusItemList:
    import capo_sagemaker.types.model_package_status_item

    out: ModelPackageStatusItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_package_status_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
