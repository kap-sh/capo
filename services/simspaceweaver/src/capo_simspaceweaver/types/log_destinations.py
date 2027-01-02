"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#LogDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_simspaceweaver.types.log_destination

LogDestinations: TypeAlias = list[
    "capo_simspaceweaver.types.log_destination.LogDestination"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogDestinations:
    import capo_simspaceweaver.types.log_destination

    out: LogDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_simspaceweaver.types.log_destination._deserialize_json(item))
    return out
