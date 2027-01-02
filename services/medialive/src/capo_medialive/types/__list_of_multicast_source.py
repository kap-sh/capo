"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMulticastSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.multicast_source

__listOfMulticastSource: TypeAlias = list[
    "capo_medialive.types.multicast_source.MulticastSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMulticastSource:
    import capo_medialive.types.multicast_source

    out: __listOfMulticastSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.multicast_source._deserialize_json(item))
    return out
