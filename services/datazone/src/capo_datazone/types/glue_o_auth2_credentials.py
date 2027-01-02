"""Generated from Smithy shape ``com.amazonaws.datazone#GlueOAuth2Credentials``."""

from typing_extensions import NotRequired, TypedDict


class GlueOAuth2Credentials(TypedDict, closed=True):
    user_managed_client_application_client_secret: NotRequired["str"]
    """<p>The user managed client application client secret of the connection. </p>"""
    access_token: NotRequired["str"]
    """<p>The access token of a connection.</p>"""
    refresh_token: NotRequired["str"]
    """<p>The refresh token of the connection.</p>"""
    jwt_token: NotRequired["str"]
    """<p>The jwt token of the connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GlueOAuth2Credentials) -> dict:
    out: dict = {}
    if "user_managed_client_application_client_secret" in value:
        out["userManagedClientApplicationClientSecret"] = value[
            "user_managed_client_application_client_secret"
        ]
    if "access_token" in value:
        out["accessToken"] = value["access_token"]
    if "refresh_token" in value:
        out["refreshToken"] = value["refresh_token"]
    if "jwt_token" in value:
        out["jwtToken"] = value["jwt_token"]
    return out


def _deserialize_json(data: dict) -> GlueOAuth2Credentials:
    out: GlueOAuth2Credentials = {}  # type: ignore[typeddict-item]
    if data.get("userManagedClientApplicationClientSecret") is not None:
        out["user_managed_client_application_client_secret"] = data[
            "userManagedClientApplicationClientSecret"
        ]
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    if data.get("refreshToken") is not None:
        out["refresh_token"] = data["refreshToken"]
    if data.get("jwtToken") is not None:
        out["jwt_token"] = data["jwtToken"]
    return out
