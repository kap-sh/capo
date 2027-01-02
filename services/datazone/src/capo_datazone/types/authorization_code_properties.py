"""Generated from Smithy shape ``com.amazonaws.datazone#AuthorizationCodeProperties``."""

from typing_extensions import NotRequired, TypedDict


class AuthorizationCodeProperties(TypedDict, closed=True):
    authorization_code: NotRequired["str"]
    """<p>The authorization code of a connection.</p>"""
    redirect_uri: NotRequired["str"]
    """<p>The redirect URI of a connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthorizationCodeProperties) -> dict:
    out: dict = {}
    if "authorization_code" in value:
        out["authorizationCode"] = value["authorization_code"]
    if "redirect_uri" in value:
        out["redirectUri"] = value["redirect_uri"]
    return out


def _deserialize_json(data: dict) -> AuthorizationCodeProperties:
    out: AuthorizationCodeProperties = {}  # type: ignore[typeddict-item]
    if data.get("authorizationCode") is not None:
        out["authorization_code"] = data["authorizationCode"]
    if data.get("redirectUri") is not None:
        out["redirect_uri"] = data["redirectUri"]
    return out
