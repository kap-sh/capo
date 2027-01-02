"""Generated from Smithy shape ``com.amazonaws.novaact#SessionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.session_summary

SessionSummaries: TypeAlias = list["capo_nova_act.types.session_summary.SessionSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SessionSummaries:
    import capo_nova_act.types.session_summary

    out: SessionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_nova_act.types.session_summary._deserialize_json(item))
    return out
