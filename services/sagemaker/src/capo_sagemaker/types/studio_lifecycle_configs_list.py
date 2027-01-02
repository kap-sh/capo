"""Generated from Smithy shape ``com.amazonaws.sagemaker#StudioLifecycleConfigsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.studio_lifecycle_config_details

StudioLifecycleConfigsList: TypeAlias = list[
    "capo_sagemaker.types.studio_lifecycle_config_details.StudioLifecycleConfigDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StudioLifecycleConfigsList:
    import capo_sagemaker.types.studio_lifecycle_config_details

    out: StudioLifecycleConfigsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.studio_lifecycle_config_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
