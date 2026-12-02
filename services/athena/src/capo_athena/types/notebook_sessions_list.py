"""Generated from Smithy shape ``com.amazonaws.athena#NotebookSessionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.notebook_session_summary

NotebookSessionsList: TypeAlias = list[
    "capo_athena.types.notebook_session_summary.NotebookSessionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: NotebookSessionsList) -> list:
    import capo_athena.types.notebook_session_summary

    out: list = []
    for item in value:
        out.append(capo_athena.types.notebook_session_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> NotebookSessionsList:
    import capo_athena.types.notebook_session_summary

    out: NotebookSessionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.notebook_session_summary.deserialize_json(item))
    return out
