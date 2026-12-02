"""Generated from Smithy shape ``com.amazonaws.credentialbroker#StartOAuthSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_credentialbroker.types.access_token
    import capo_credentialbroker.types.authorization_url
    import capo_credentialbroker.types.session_status
    import capo_credentialbroker.types.session_uri


class StartOAuthSessionResponse(TypedDict, closed=True):
    authorization_url: NotRequired[
        "capo_credentialbroker.types.authorization_url.AuthorizationUrl"
    ]
    """<p>The URL to send the end user's browser to so they can grant consent. Present only when consent is required; absent when a token was available and is returned instead.</p>"""
    session_uri: NotRequired["capo_credentialbroker.types.session_uri.SessionUri"]
    """<p>Opaque handle to the pending consent session. Present only when interactive consent is required (absent when accessToken is returned).</p>"""
    session_status: NotRequired[
        "capo_credentialbroker.types.session_status.SessionStatus"
    ]
    """<p>Status of the session (IN_PROGRESS when consent is required).</p>"""
    access_token: NotRequired["capo_credentialbroker.types.access_token.AccessToken"]
    """<p>Present only when a valid token already existed (no consent needed).</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>Expiry of accessToken when returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartOAuthSessionResponse) -> dict:
    out: dict = {}
    if "authorization_url" in value:
        out["authorizationUrl"] = value["authorization_url"]
    if "session_uri" in value:
        out["sessionUri"] = value["session_uri"]
    if "session_status" in value:
        import capo_credentialbroker.types.session_status

        out["sessionStatus"] = (
            capo_credentialbroker.types.session_status.serialize_json(
                value["session_status"]
            )
        )
    if "access_token" in value:
        out["accessToken"] = value["access_token"]
    if "expires_at" in value:
        import capo_credentialbroker.types._prelude.timestamp

        out["expiresAt"] = (
            capo_credentialbroker.types._prelude.timestamp.serialize_json(
                value["expires_at"]
            )
        )
    return out


def deserialize_json(data: dict) -> StartOAuthSessionResponse:
    out: StartOAuthSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizationUrl") is not None:
        out["authorization_url"] = data["authorizationUrl"]
    if data.get("sessionUri") is not None:
        out["session_uri"] = data["sessionUri"]
    if data.get("sessionStatus") is not None:
        import capo_credentialbroker.types.session_status

        out["session_status"] = (
            capo_credentialbroker.types.session_status.deserialize_json(
                data["sessionStatus"]
            )
        )
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    if data.get("expiresAt") is not None:
        import capo_credentialbroker.types._prelude.timestamp

        out["expires_at"] = (
            capo_credentialbroker.types._prelude.timestamp.deserialize_json(
                data["expiresAt"]
            )
        )
    return out


def redact_sensitive(value: StartOAuthSessionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
