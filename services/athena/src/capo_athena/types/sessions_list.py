"""Generated from Smithy shape ``com.amazonaws.athena#SessionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.session_summary

SessionsList: TypeAlias = list["capo_athena.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def serialize_json(value: SessionsList) -> list:
    import capo_athena.types.session_summary

    out: list = []
    for item in value:
        out.append(capo_athena.types.session_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> SessionsList:
    import capo_athena.types.session_summary

    out: SessionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.session_summary.deserialize_json(item))
    return out
