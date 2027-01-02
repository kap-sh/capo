"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ReasonSummary``."""

from typing_extensions import NotRequired, TypedDict


class ReasonSummary(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>A description of the reasoning of a result of checking for access.</p>"""
    statement_index: NotRequired["int"]
    """<p>The index number of the reason statement.</p>"""
    statement_id: NotRequired["str"]
    """<p>The identifier for the reason statement.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReasonSummary:
    out: ReasonSummary = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("statementIndex") is not None:
        out["statement_index"] = data["statementIndex"]
    if data.get("statementId") is not None:
        out["statement_id"] = data["statementId"]
    return out
