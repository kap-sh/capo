"""Generated from Smithy shape ``com.amazonaws.datazone#BasicAuthenticationCredentials``."""

from typing_extensions import NotRequired, TypedDict


class BasicAuthenticationCredentials(TypedDict, closed=True):
    user_name: NotRequired["str"]
    """<p>The user name for the connecion.</p>"""
    password: NotRequired["str"]
    """<p>The password for a connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BasicAuthenticationCredentials) -> dict:
    out: dict = {}
    if "user_name" in value:
        out["userName"] = value["user_name"]
    if "password" in value:
        out["password"] = value["password"]
    return out
