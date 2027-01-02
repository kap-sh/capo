"""Generated from Smithy shape ``com.amazonaws.sustainability#DimensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.dimension

DimensionList: TypeAlias = list["capo_sustainability.types.dimension.Dimension"]


# --- restJson1 ser/de ---
def _serialize_json(value: DimensionList) -> list:
    import capo_sustainability.types.dimension

    out: list = []
    for item in value:
        out.append(capo_sustainability.types.dimension._serialize_json(item))
    return out
