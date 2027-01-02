"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelPackageArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_package_arn

ModelPackageArnList: TypeAlias = list[
    "capo_sagemaker.types.model_package_arn.ModelPackageArn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelPackageArnList) -> list:
    return list(value)
