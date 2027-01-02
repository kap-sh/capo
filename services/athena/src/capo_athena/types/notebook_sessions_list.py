"""Generated from Smithy shape ``com.amazonaws.athena#NotebookSessionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.notebook_session_summary

NotebookSessionsList: TypeAlias = list[
    "capo_athena.types.notebook_session_summary.NotebookSessionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NotebookSessionsList:
    import capo_athena.types.notebook_session_summary

    out: NotebookSessionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.notebook_session_summary._deserialize_json(item))
    return out
