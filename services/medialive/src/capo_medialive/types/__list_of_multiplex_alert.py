"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMultiplexAlert``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_alert

__listOfMultiplexAlert: TypeAlias = list[
    "capo_medialive.types.multiplex_alert.MultiplexAlert"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMultiplexAlert:
    import capo_medialive.types.multiplex_alert

    out: __listOfMultiplexAlert = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.multiplex_alert._deserialize_json(item))
    return out
