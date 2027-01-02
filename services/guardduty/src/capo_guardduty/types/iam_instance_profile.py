"""Generated from Smithy shape ``com.amazonaws.guardduty#IamInstanceProfile``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class IamInstanceProfile(TypedDict, closed=True):
    arn: NotRequired["capo_guardduty.types.string.String"]
    """<p>The profile ARN of the EC2 instance.</p>"""
    id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The profile ID of the EC2 instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IamInstanceProfile:
    out: IamInstanceProfile = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
