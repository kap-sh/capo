"""Generated from Smithy shape ``com.amazonaws.athena#CreatePresignedNotebookUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.session_id


class CreatePresignedNotebookUrlRequest(TypedDict, closed=True):
    session_id: "capo_athena.types.session_id.SessionId"
    """<p>The session ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePresignedNotebookUrlRequest) -> dict:
    out: dict = {}
    return out
