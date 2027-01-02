"""Generated from Smithy shape ``com.amazonaws.codecatalyst#EmailAddress``."""

from typing_extensions import NotRequired, TypedDict


class EmailAddress(TypedDict, closed=True):
    email: NotRequired["str"]
    """<p>The email address.</p>"""
    verified: NotRequired["bool"]
    """<p>Whether the email address has been verified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EmailAddress:
    out: EmailAddress = {}  # type: ignore[typeddict-item]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("verified") is not None:
        out["verified"] = data["verified"]
    return out
