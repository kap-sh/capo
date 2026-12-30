"""Generated from Smithy shape ``com.amazonaws.finspace#Volumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.volume

Volumes: TypeAlias = list["capo_finspace.types.volume.Volume"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Volumes:
    import capo_finspace.types.volume

    out: Volumes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.volume.deserialize_json(item))
    return out
