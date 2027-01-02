"""Generated from Smithy shape ``com.amazonaws.connect#StateTransitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.state_transition

StateTransitions: TypeAlias = list[
    "capo_connect.types.state_transition.StateTransition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StateTransitions:
    import capo_connect.types.state_transition

    out: StateTransitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.state_transition._deserialize_json(item))
    return out
