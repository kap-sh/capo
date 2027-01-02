"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#LocationStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.location_state

LocationStates: TypeAlias = list[
    "capo_gameliftstreams.types.location_state.LocationState"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LocationStates:
    import capo_gameliftstreams.types.location_state

    out: LocationStates = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gameliftstreams.types.location_state._deserialize_json(item))
    return out
