"""Generated from Smithy shape ``com.amazonaws.connect#Credentials``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.security_token
    import capo_connect.types.timestamp


class Credentials(TypedDict, closed=True):
    access_token: NotRequired["capo_connect.types.security_token.SecurityToken"]
    """<p>An access token generated for a federated user to access Connect Customer.</p>"""
    access_token_expiration: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>A token generated with an expiration time for the session a user is logged in to Connect Customer.</p>"""
    refresh_token: NotRequired["capo_connect.types.security_token.SecurityToken"]
    """<p>Renews a token generated for a user to access the Connect Customer instance.</p>"""
    refresh_token_expiration: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>Renews the expiration timer for a generated token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Credentials:
    out: Credentials = {}  # type: ignore[typeddict-item]
    if data.get("AccessToken") is not None:
        out["access_token"] = data["AccessToken"]
    if data.get("AccessTokenExpiration") is not None:
        import capo_connect.types.timestamp

        out["access_token_expiration"] = capo_connect.types.timestamp._deserialize_json(
            data["AccessTokenExpiration"]
        )
    if data.get("RefreshToken") is not None:
        out["refresh_token"] = data["RefreshToken"]
    if data.get("RefreshTokenExpiration") is not None:
        import capo_connect.types.timestamp

        out["refresh_token_expiration"] = (
            capo_connect.types.timestamp._deserialize_json(
                data["RefreshTokenExpiration"]
            )
        )
    return out
