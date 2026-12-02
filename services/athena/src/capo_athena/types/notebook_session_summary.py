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
def serialize_json(value: NotebookSessionSummary) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["SessionId"] = value["session_id"]
    if "creation_time" in value:
        import capo_athena.types.date

        out["CreationTime"] = capo_athena.types.date.serialize_json(
            value["creation_time"]
        )
    return out


def deserialize_json(data: dict) -> NotebookSessionSummary:
    out: NotebookSessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("CreationTime") is not None:
        import capo_athena.types.date

        out["creation_time"] = capo_athena.types.date.deserialize_json(
            data["CreationTime"]
        )
    return out
