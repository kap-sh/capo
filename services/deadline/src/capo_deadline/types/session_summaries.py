"""Generated from Smithy shape ``com.amazonaws.deadline#SessionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.session_summary

SessionSummaries: TypeAlias = list["capo_deadline.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SessionSummaries:
    import capo_deadline.types.session_summary

    out: SessionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.session_summary.deserialize_json(item))
    return out
