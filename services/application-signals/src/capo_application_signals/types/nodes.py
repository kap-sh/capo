"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Nodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_signals.types.node

Nodes: TypeAlias = list["capo_application_signals.types.node.Node"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Nodes:
    import capo_application_signals.types.node

    out: Nodes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_signals.types.node._deserialize_json(item))
    return out
