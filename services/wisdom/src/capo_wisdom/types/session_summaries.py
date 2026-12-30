"""Generated from Smithy shape ``com.amazonaws.wisdom#SessionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.session_summary

SessionSummaries: TypeAlias = list["capo_wisdom.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SessionSummaries:
    import capo_wisdom.types.session_summary

    out: SessionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wisdom.types.session_summary.deserialize_json(item))
    return out
