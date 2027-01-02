"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateProfileShareOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.share_id


class CreateProfileShareOutput(TypedDict, closed=True):
    share_id: NotRequired["capo_wellarchitected.types.share_id.ShareId"]
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateProfileShareOutput:
    out: CreateProfileShareOutput = {}  # type: ignore[typeddict-item]
    if data.get("ShareId") is not None:
        out["share_id"] = data["ShareId"]
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    return out
