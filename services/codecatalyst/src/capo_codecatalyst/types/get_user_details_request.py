"""Generated from Smithy shape ``com.amazonaws.codecatalyst#GetUserDetailsRequest``."""

from typing_extensions import NotRequired, TypedDict


class GetUserDetailsRequest(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The system-generated unique ID of the user. </p>"""
    user_name: NotRequired["str"]
    """<p>The name of the user as displayed in Amazon CodeCatalyst.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUserDetailsRequest) -> dict:
    out: dict = {}
    return out
