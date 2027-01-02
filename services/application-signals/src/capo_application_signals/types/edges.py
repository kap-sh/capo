"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Edges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.edge

Edges: TypeAlias = list["capo_application_signals.types.edge.Edge"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Edges:
    import capo_application_signals.types.edge

    out: Edges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.edge._deserialize_json(item))
    return out
