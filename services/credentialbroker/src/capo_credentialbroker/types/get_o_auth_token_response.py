"""Generated from Smithy shape ``com.amazonaws.credentialbroker#GetOAuthTokenResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_credentialbroker.types.access_token
    import capo_credentialbroker.types.session_status


class GetOAuthTokenResponse(TypedDict, closed=True):
    access_token: NotRequired["capo_credentialbroker.types.access_token.AccessToken"]
    """<p>The access token. Present it to the third-party API as a bearer credential.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>When the access token expires. Absent when the authorization server does not report an expiry, in which case the token's lifetime is whatever that server applies.</p>"""
    session_status: NotRequired[
        "capo_credentialbroker.types.session_status.SessionStatus"
    ]
    """<p>Status of the consent session named in the request, so a repeated call can tell whether the user has finished granting consent.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetOAuthTokenResponse) -> dict:
    out: dict = {}
    if "access_token" in value:
        out["accessToken"] = value["access_token"]
    if "expires_at" in value:
        import capo_credentialbroker.types._prelude.timestamp

        out["expiresAt"] = (
            capo_credentialbroker.types._prelude.timestamp.serialize_json(
                value["expires_at"]
            )
        )
    if "session_status" in value:
        import capo_credentialbroker.types.session_status

        out["sessionStatus"] = (
            capo_credentialbroker.types.session_status.serialize_json(
                value["session_status"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetOAuthTokenResponse:
    out: GetOAuthTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessToken") is not None:
        out["access_token"] = data["accessToken"]
    if data.get("expiresAt") is not None:
        import capo_credentialbroker.types._prelude.timestamp

        out["expires_at"] = (
            capo_credentialbroker.types._prelude.timestamp.deserialize_json(
                data["expiresAt"]
            )
        )
    if data.get("sessionStatus") is not None:
        import capo_credentialbroker.types.session_status

        out["session_status"] = (
            capo_credentialbroker.types.session_status.deserialize_json(
                data["sessionStatus"]
            )
        )
    return out


def redact_sensitive(value: GetOAuthTokenResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
