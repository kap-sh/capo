"""Generated from Smithy shape ``com.amazonaws.amplifybackend#CreateTokenResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class CreateTokenResponse(TypedDict, closed=True):
    app_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The app ID.</p>"""
    challenge_code: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>One-time challenge code for authenticating into the Amplify Admin UI.</p>"""
    session_id: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>A unique ID provided when creating a new challenge token.</p>"""
    ttl: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>The expiry time for the one-time generated token code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTokenResponse:
    out: CreateTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    if data.get("challengeCode") is not None:
        out["challenge_code"] = data["challengeCode"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("ttl") is not None:
        out["ttl"] = data["ttl"]
    return out
