"""Generated from Smithy shape ``com.amazonaws.athena#NotebookSessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.date
    import capo_athena.types.session_id


class NotebookSessionSummary(TypedDict, closed=True):
    session_id: NotRequired["capo_athena.types.session_id.SessionId"]
    """<p>The notebook session ID.</p>"""
    creation_time: NotRequired["capo_athena.types.date.Date"]
    """<p>The time when the notebook session was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotebookSessionSummary:
    out: NotebookSessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("CreationTime") is not None:
        import capo_athena.types.date

        out["creation_time"] = capo_athena.types.date._deserialize_json(
            data["CreationTime"]
        )
    return out
