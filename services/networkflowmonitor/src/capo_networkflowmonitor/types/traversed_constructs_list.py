"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#TraversedConstructsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.traversed_component

TraversedConstructsList: TypeAlias = list[
    "capo_networkflowmonitor.types.traversed_component.TraversedComponent"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TraversedConstructsList:
    import capo_networkflowmonitor.types.traversed_component

    out: TraversedConstructsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkflowmonitor.types.traversed_component.deserialize_json(item)
        )
    return out
