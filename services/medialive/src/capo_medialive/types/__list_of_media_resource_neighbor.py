"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMediaResourceNeighbor``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.media_resource_neighbor

__listOfMediaResourceNeighbor: TypeAlias = list[
    "capo_medialive.types.media_resource_neighbor.MediaResourceNeighbor"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMediaResourceNeighbor:
    import capo_medialive.types.media_resource_neighbor

    out: __listOfMediaResourceNeighbor = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.media_resource_neighbor._deserialize_json(item))
    return out
