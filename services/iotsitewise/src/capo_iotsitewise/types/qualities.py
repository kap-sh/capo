"""Generated from Smithy shape ``com.amazonaws.iotsitewise#Qualities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.quality

Qualities: TypeAlias = list["capo_iotsitewise.types.quality.Quality"]


# --- restJson1 ser/de ---
def _serialize_json(value: Qualities) -> list:
    import capo_iotsitewise.types.quality

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.quality._serialize_json(item))
    return out
