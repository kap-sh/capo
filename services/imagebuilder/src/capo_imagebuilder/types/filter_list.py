"""Generated from Smithy shape ``com.amazonaws.imagebuilder#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.filter

FilterList: TypeAlias = list["capo_imagebuilder.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterList) -> list:
    import capo_imagebuilder.types.filter

    out: list = []
    for item in value:
        out.append(capo_imagebuilder.types.filter._serialize_json(item))
    return out
