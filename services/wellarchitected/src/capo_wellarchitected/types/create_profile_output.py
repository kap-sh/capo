"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateProfileOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.profile_version


class CreateProfileOutput(TypedDict, closed=True):
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""
    profile_version: NotRequired[
        "capo_wellarchitected.types.profile_version.ProfileVersion"
    ]
    """<p>Version of the profile.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProfileOutput:
    out: CreateProfileOutput = {}  # type: ignore[typeddict-item]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    if data.get("ProfileVersion") is not None:
        out["profile_version"] = data["ProfileVersion"]
    return out
