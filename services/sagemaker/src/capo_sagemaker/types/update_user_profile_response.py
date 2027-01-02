"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateUserProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.user_profile_arn


class UpdateUserProfileResponse(TypedDict, closed=True):
    user_profile_arn: NotRequired[
        "capo_sagemaker.types.user_profile_arn.UserProfileArn"
    ]
    """<p>The user profile Amazon Resource Name (ARN).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateUserProfileResponse:
    out: UpdateUserProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserProfileArn") is not None:
        out["user_profile_arn"] = data["UserProfileArn"]
    return out
