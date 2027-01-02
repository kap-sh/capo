"""Generated from Smithy shape ``com.amazonaws.amplifybackend#DeleteTokenRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class DeleteTokenRequest(TypedDict, closed=True):
    app_id: "capo_amplifybackend.types.__string.__string"
    """<p>The app ID.</p>"""
    session_id: "capo_amplifybackend.types.__string.__string"
    """<p>The session ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTokenRequest) -> dict:
    out: dict = {}
    return out
