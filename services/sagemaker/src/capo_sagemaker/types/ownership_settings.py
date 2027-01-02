"""Generated from Smithy shape ``com.amazonaws.sagemaker#OwnershipSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.user_profile_name


class OwnershipSettings(TypedDict, closed=True):
    owner_user_profile_name: NotRequired[
        "capo_sagemaker.types.user_profile_name.UserProfileName"
    ]
    """<p>The user profile who is the owner of the space.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OwnershipSettings) -> dict:
    out: dict = {}
    if "owner_user_profile_name" in value:
        out["OwnerUserProfileName"] = value["owner_user_profile_name"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> OwnershipSettings:
    out: OwnershipSettings = {}  # type: ignore[typeddict-item]
    if data.get("OwnerUserProfileName") is not None:
        out["owner_user_profile_name"] = data["OwnerUserProfileName"]
    return out
