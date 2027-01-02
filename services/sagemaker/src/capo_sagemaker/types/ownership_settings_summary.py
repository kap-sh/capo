"""Generated from Smithy shape ``com.amazonaws.sagemaker#OwnershipSettingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.user_profile_name


class OwnershipSettingsSummary(TypedDict, closed=True):
    owner_user_profile_name: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>The user profile who is the owner of the space.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OwnershipSettingsSummary:
    out: OwnershipSettingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("OwnerUserProfileName") is not None:
        out["owner_user_profile_name"] = data["OwnerUserProfileName"]
    return out
