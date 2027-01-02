"""Generated from Smithy shape ``com.amazonaws.credentialbroker#CompleteOAuthSessionBindingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.session_uri


class CompleteOAuthSessionBindingRequest(TypedDict, closed=True):
    session_uri: "capo_credentialbroker.types.session_uri.SessionUri"
    """<p>The session handle from StartOAuthSession.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CompleteOAuthSessionBindingRequest) -> dict:
    out: dict = {}
    out["sessionUri"] = value["session_uri"]
    return out
