"""Generated from Smithy shape ``com.amazonaws.credentialbroker#CompleteOAuthSessionBindingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.session_uri


class CompleteOAuthSessionBindingResponse(TypedDict, closed=True):
    session_uri: "capo_credentialbroker.types.session_uri.SessionUri"
    """<p>Echoes the bound session handle.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CompleteOAuthSessionBindingResponse) -> dict:
    out: dict = {}
    out["sessionUri"] = value["session_uri"]
    return out


def deserialize_json(data: dict) -> CompleteOAuthSessionBindingResponse:
    out: CompleteOAuthSessionBindingResponse = {}  # type: ignore[typeddict-item]
    if data.get("sessionUri") is not None:
        out["session_uri"] = data["sessionUri"]
    else:
        out["session_uri"] = ""
    return out
