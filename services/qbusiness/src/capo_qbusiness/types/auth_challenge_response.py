"""Generated from Smithy shape ``com.amazonaws.qbusiness#AuthChallengeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.authorization_response_map


class AuthChallengeResponse(TypedDict, closed=True):
    response_map: (
        "capo_qbusiness.types.authorization_response_map.AuthorizationResponseMap"
    )
    """<p>The mapping of key-value pairs in an authentication challenge response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuthChallengeResponse) -> dict:
    out: dict = {}
    import capo_qbusiness.types.authorization_response_map

    out["responseMap"] = (
        capo_qbusiness.types.authorization_response_map._serialize_json(
            value["response_map"]
        )
    )
    return out
