"""Generated from Smithy shape ``com.amazonaws.connectparticipant#GetAuthenticationUrlResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.authentication_url


class GetAuthenticationUrlResponse(TypedDict, closed=True):
    authentication_url: NotRequired[
        "capo_connectparticipant.types.authentication_url.AuthenticationUrl"
    ]
    """<p>The URL where the customer will sign in to the identity provider. This URL contains the authorize endpoint for the Cognito UserPool used in the authentication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAuthenticationUrlResponse:
    out: GetAuthenticationUrlResponse = {}  # type: ignore[typeddict-item]
    if data.get("AuthenticationUrl") is not None:
        out["authentication_url"] = data["AuthenticationUrl"]
    return out
