"""Generated from Smithy shape ``com.amazonaws.finspace#KxVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_volume

KxVolumes: TypeAlias = list["capo_finspace.types.kx_volume.KxVolume"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> KxVolumes:
    import capo_finspace.types.kx_volume

    out: KxVolumes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace.types.kx_volume.deserialize_json(item))
    return out
