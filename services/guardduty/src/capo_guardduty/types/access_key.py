"""Generated from Smithy shape ``com.amazonaws.guardduty#AccessKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class AccessKey(TypedDict, closed=True):
    principal_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>Principal ID of the user.</p>"""
    user_name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name of the user.</p>"""
    user_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>Type of the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccessKey:
    out: AccessKey = {}  # type: ignore[typeddict-item]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    if data.get("userName") is not None:
        out["user_name"] = data["userName"]
    if data.get("userType") is not None:
        out["user_type"] = data["userType"]
    return out
