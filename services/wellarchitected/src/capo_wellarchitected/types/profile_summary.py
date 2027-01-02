"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.aws_account_id
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.profile_description
    import capo_wellarchitected.types.profile_name
    import capo_wellarchitected.types.profile_version


class ProfileSummary(TypedDict, closed=True):
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""
    profile_version: NotRequired[
        "capo_wellarchitected.types.profile_version.ProfileVersion"
    ]
    """<p>The profile version.</p>"""
    profile_name: NotRequired["capo_wellarchitected.types.profile_name.ProfileName"]
    """<p>The profile name.</p>"""
    profile_description: NotRequired[
        "capo_wellarchitected.types.profile_description.ProfileDescription"
    ]
    """<p>The profile description.</p>"""
    owner: NotRequired["capo_wellarchitected.types.aws_account_id.AwsAccountId"]
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the profile was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the profile was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileSummary:
    out: ProfileSummary = {}  # type: ignore[typeddict-item]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    if data.get("ProfileVersion") is not None:
        out["profile_version"] = data["ProfileVersion"]
    if data.get("ProfileName") is not None:
        out["profile_name"] = data["ProfileName"]
    if data.get("ProfileDescription") is not None:
        out["profile_description"] = data["ProfileDescription"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("CreatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["created_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    return out
