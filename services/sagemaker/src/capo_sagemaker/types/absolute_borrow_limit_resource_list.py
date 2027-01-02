"""Generated from Smithy shape ``com.amazonaws.sagemaker#AbsoluteBorrowLimitResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.compute_quota_resource_config

AbsoluteBorrowLimitResourceList: TypeAlias = list[
    "capo_sagemaker.types.compute_quota_resource_config.ComputeQuotaResourceConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AbsoluteBorrowLimitResourceList) -> list:
    import capo_sagemaker.types.compute_quota_resource_config

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.compute_quota_resource_config._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AbsoluteBorrowLimitResourceList:
    import capo_sagemaker.types.compute_quota_resource_config

    out: AbsoluteBorrowLimitResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.compute_quota_resource_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
