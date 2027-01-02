"""Generated from Smithy shape ``com.amazonaws.athena#SessionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.session_summary

SessionsList: TypeAlias = list["capo_athena.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SessionsList:
    import capo_athena.types.session_summary

    out: SessionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.session_summary._deserialize_json(item))
    return out
