"""Generated from Smithy shape ``com.amazonaws.sagemaker#AppImageConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.app_image_config_details

AppImageConfigList: TypeAlias = list[
    "capo_sagemaker.types.app_image_config_details.AppImageConfigDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AppImageConfigList:
    import capo_sagemaker.types.app_image_config_details

    out: AppImageConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.app_image_config_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
