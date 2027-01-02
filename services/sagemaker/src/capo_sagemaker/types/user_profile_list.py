"""Generated from Smithy shape ``com.amazonaws.sagemaker#UserProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.user_profile_details

UserProfileList: TypeAlias = list[
    "capo_sagemaker.types.user_profile_details.UserProfileDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserProfileList:
    import capo_sagemaker.types.user_profile_details

    out: UserProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.user_profile_details._deserialize_aws_json_1_1(item)
        )
    return out
