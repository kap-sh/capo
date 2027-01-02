"""Generated from Smithy shape ``com.amazonaws.imagebuilder#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.filter_value

FilterValues: TypeAlias = list["capo_imagebuilder.types.filter_value.FilterValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: FilterValues) -> list:
    return list(value)
