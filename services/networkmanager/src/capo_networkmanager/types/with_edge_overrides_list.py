"""Generated from Smithy shape ``com.amazonaws.networkmanager#WithEdgeOverridesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.edge_override

WithEdgeOverridesList: TypeAlias = list[
    "capo_networkmanager.types.edge_override.EdgeOverride"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WithEdgeOverridesList:
    import capo_networkmanager.types.edge_override

    out: WithEdgeOverridesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.edge_override._deserialize_json(item))
    return out
